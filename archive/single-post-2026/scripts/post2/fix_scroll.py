"""Sửa layout khi cuộn ≤991 (Figma 881:38264): dải trắng full-width + bóng sau header cho hộp NỘI DUNG,
hộp cao 40, ẩn nút mục lục nổi của plugin ftwp. Ghi shell 494682 + sidebar 494685 (backup đã lưu trước)."""
import sys, json; sys.path.insert(0, 'scripts')
from lib import bricks_mcp as bm

# ── shell
sh = bm.get_template(494682)['elements']
OLD_T = '#brxe-fag7u6 > .sp26-layout__aside{order:-1;flex:none;width:100%;position:sticky;top:69px;z-index:5}'
NEW_T = ('#brxe-fag7u6 > .sp26-layout__aside{order:-1;flex:none;width:auto;position:sticky;top:77px;z-index:5;'
         'margin-left:-24px;margin-right:-24px;padding-left:24px;padding-right:24px;background:#fff;transition:box-shadow .15s}'
         '#brxe-fag7u6 > .sp26-layout__aside.is-stuck{box-shadow:0 -12px 0 #fff,0 4px 1px rgba(0,0,0,.02),0 4px 2px rgba(0,0,0,.05)}')
MOB = '#brxe-fag7u6 > .sp26-layout__aside{margin-left:-16px;margin-right:-16px;padding-left:16px;padding-right:16px}'
for e in sh:
    if e['id'] == 'fag7u6':
        s = e['settings']; assert s['_cssCustom:tablet_portrait'].count(OLD_T) == 1
        s['_cssCustom:tablet_portrait'] = s['_cssCustom:tablet_portrait'].replace(OLD_T, NEW_T)
        assert '_cssCustom:mobile_portrait' not in s
        s['_cssCustom:mobile_portrait'] = MOB
n = len(sh)
r = bm.set_template_content(494682, sh, sync_css=True); print('shell', r.get('saved_elements'), n)

# ── sidebar
sd = bm.get_template(494685)['elements']
OLD_P = '#brxe-jqteak .sp26-toc{position:static;max-height:none;padding:11px;'
FTWP = '\n/* Plugin Fixed TOC (ftwp) tự chèn nút mục lục nổi góc phải → trùng với mục lục 2026, Figma không có */\nbody #ftwp-container{display:none!important}'
STUCK = '''
/* Figma 881:38264: <=991 khi hộp mục lục đã dính dưới header → thêm class is-stuck cho .sp26-layout__aside
   (dải nền trắng phía trên + bóng đổ, CSS ở template shell). */
(function () {
  if (window.sp26StuckInit) return;
  window.sp26StuckInit = true;
  var mq = window.matchMedia('(max-width: 991px)'), raf = 0;
  function check() {
    raf = 0;
    var a = document.querySelector('.sp26-layout__aside');
    if (!a) return;
    var on = mq.matches && a.getBoundingClientRect().top <= parseFloat(getComputedStyle(a).top) + 0.5;
    a.classList.toggle('is-stuck', on);
  }
  function req() { if (!raf) raf = requestAnimationFrame(check); }
  window.addEventListener('scroll', req, { passive: true });
  window.addEventListener('resize', req);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', check); else check();
})();
</script>'''
for e in sd:
    s = e['settings']
    if e['id'] == 'jqteak':
        t = s['_cssCustom:tablet_portrait']; assert t.count(OLD_P) == 1
        s['_cssCustom:tablet_portrait'] = t.replace(OLD_P, '#brxe-jqteak .sp26-toc{position:static;max-height:none;padding:9px 11px;')
        assert 'ftwp-container' not in s['_cssCustom']; s['_cssCustom'] += FTWP
    if e['id'] == 'xr3veu':
        j = s['javascriptCode']; assert j.rstrip().endswith('</script>') and 'sp26StuckInit' not in j
        j = j.replace('hộp mục lục dính 44+12', 'dải mục lục dính 12+40+12')
        s['javascriptCode'] = j.rstrip()[:-len('</script>')].rstrip() + '\n' + STUCK.lstrip('\n') + '\n'
n2 = len(sd)
r = bm.set_template_content(494685, sd, sync_css=True); print('side', r.get('saved_elements'), n2)
b = bm.get_template(494685)['elements']; print('side js', sum(1 for x in b if x['name'] == 'code' and x['settings'].get('javascriptCode')))
