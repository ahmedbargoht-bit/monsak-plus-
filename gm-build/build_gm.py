# Build gm-app.html from the administrator app plus the GM mobile layer.
# Usage: python3 build_gm.py <source.html> <output.html>
import io, re, sys
src, out = sys.argv[1], sys.argv[2]
s = io.open(src, encoding='utf-8').read()
import os
here = os.path.dirname(os.path.abspath(__file__))
layer = io.open(os.path.join(here, 'gm_mobile.html'), encoding='utf-8').read()

def rep(a, b, n=None, optional=False):
    global s
    c = s.count(a)
    assert (optional or c > 0) and (n is None or c == n or (optional and c == 0)), (a[:70], c)
    s = s.replace(a, b)
    return c

# 1) Header: GM app name, icon, and manifest
rep('<meta name="theme-color" content="#4B3C1A"/>', '<meta name="theme-color" content="#3D2E0F"/>', 1)
rep('<meta name="apple-mobile-web-app-title" content="لوحة التحكم"/>', '<meta name="apple-mobile-web-app-title" content="مدير عام"/>', 1)
rep('<link rel="manifest" href="manifest.json"/>', '<link rel="manifest" href="manifest-gm.json"/>\n<link rel="icon" type="image/png" sizes="192x192" href="icon-gm-192.png"/>\n<link rel="icon" type="image/png" sizes="512x512" href="icon-gm-512.png"/>', 1)
rep('<link rel="apple-touch-icon" href="icon-192.png"/>', '<link rel="apple-touch-icon" href="icon-gm-192.png"/>', 1)
rep('<title>MT Admin</title>', '<title>المدير العام</title>', 1)
s = s.replace('<meta charset="UTF-8"/>', '<meta charset="UTF-8"/>\n<meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate"/>\n<meta http-equiv="Pragma" content="no-cache"/>\n<meta http-equiv="Expires" content="0"/>', 1)
s = s.replace('<!--\n', '<!-- gm-app — تطبيق المدير العام: نسخة من لوحة التحكم (مبنية تلقائياً من mansek-admin.html — ماتعدلش هنا، عدّل اللوحة وابني تاني)\n', 1)

# 2) Replace administrator identity with GM identity
counts = {}
counts['obj'] = rep("{name:'admin',role:'admin'}", "{name:'gm_admin',role:'gm'}", optional=True)
counts['url'] = rep("name=eq.admin&role=eq.admin", "name=eq.gm_admin&role=eq.gm", optional=True)
counts['rpc'] = rep("p_name:'admin'", "p_name:'gm_admin'", 3)
# 3) Login screen
rep('<input type="text" id="l-user" placeholder="admin" value="admin" readonly', '<input type="text" id="l-user" placeholder="المدير العام" value="المدير العام" readonly', 1, optional=True)
rep('<i class="ti ti-login"></i> دخول إلى لوحة التحكم', '<i class="ti ti-login"></i> دخول — المدير العام', 1, optional=True)

# 4) Service worker for the GM app
sw = io.open(os.path.join(here, 'gm_sw.js'), encoding='utf-8').read()
# 5) Append the mobile layer and SW before the final </body>
k = s.rindex('</body>')
s = s[:k] + layer + '\n<script>\n' + sw + '\n</script>\n' + s[k:]
io.open(out, 'w', encoding='utf-8').write(s)
print('ok', counts)
