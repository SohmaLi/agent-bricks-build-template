"""Bài post mới từ Figma 1470:45971 ("Bài blog post - desktop") — sinh markup Gutenberg.

Map khối Figma → block đang được CSS `.sp26-article` (body 494684) hỗ trợ:
  Sapo 1470:46018            → đoạn <p> đầu bài (CSS :first-child)
  Key points 1489:45403      → GB default/gutenb-single-post-2025-key-points
  Quảng cáo dịch vụ (×4)     → nvx/blockquote-block basic/info (chưa có block riêng — ghi trong báo cáo)
  _Expert Tips (×6)          → GB default/gutenb-singlepost-2026-box-trich-dan
  Process Overview / Feature Snippet → vnx/featured-snippet (h2 + ol link)
  comparison-columns         → nvx/compare-block
  Table (×3)                 → core table 3 cột (mobile: hàng nhãn + lưới 2 cột)
  Note-block                 → nvx/blockquote-block basic/warning (có tiêu đề "Lưu ý")
  Video Embed                → core embed YouTube (video VPS đang dùng ở bài vps-tot-nhat)
  highlight-code-block       → core/code (pre.wp-block-code — J9 thêm nút Copy)
  FAQ                        → rank-math/faq-block
  Most popular               → nvx/blockquote-block urls
Link không có trong Figma → "#". Xuất ra post2/content.html.
"""
import json, html, random, string, time

import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import sp26site
_IF = '../scratch/sp2026/post2/images.json' if sp26site.STAG else f'../scratch/sp2026/post2/images-{sp26site.HOST}.json'
IMG = json.load(open(_IF))
_MED = json.load(open(sp26site.MEDIA))
I1, I2, I3, I4 = (IMG[k] for k in ['I1470:46022;796:26622', 'I1470:46029;796:26622',
                                   'I1470:46039;796:26622', 'I1470:46044;796:26622'])
out = []
def add(s): out.append(s.strip('\n'))
def j(d): return json.dumps(d, ensure_ascii=False).replace('--', '\\u002d\\u002d').replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
def bid(): return ''.join(random.choice(string.ascii_lowercase + string.digits) for _ in range(8))

def p(t): add(f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->')
def h(t, lvl=2, anchor=None):
    a = {}; ida = ''
    if lvl != 2: a['level'] = lvl
    if anchor: a['anchor'] = anchor; ida = f' id="{anchor}"'
    att = (' ' + json.dumps(a)) if a else ''
    add(f'<!-- wp:heading{att} -->\n<h{lvl} class="wp-block-heading"{ida}>{t}</h{lvl}>\n<!-- /wp:heading -->')
def img(m, cap):
    add(f'<!-- wp:image {{"id":{m["id"]},"sizeSlug":"full","linkDestination":"none"}} -->\n'
        f'<figure class="wp-block-image size-full"><img src="{m["url"]}" alt="{html.escape(m["alt"])}" class="wp-image-{m["id"]}"/>'
        f'<figcaption class="wp-element-caption">{cap}</figcaption></figure>\n<!-- /wp:image -->')
def li(t, inner=''): return f'<!-- wp:list-item -->\n<li>{t}{inner}</li>\n<!-- /wp:list-item -->'
def ul(items, ordered=False, raw=False):
    tag = 'ol' if ordered else 'ul'; att = ' {"ordered":true}' if ordered else ''
    body = '\n\n'.join(items if raw else [li(x) for x in items])
    return f'<!-- wp:list{att} -->\n<{tag} class="wp-block-list">{body}</{tag}>\n<!-- /wp:list -->'
def nvx(data): add('<!-- wp:nvx/blockquote-block ' + j({'name': 'nvx/blockquote-block', 'data': data, 'mode': 'preview'}) + ' /-->')
def basic(kind, content):
    nvx({'block_type': 'basic', '_block_type': 'field_66c6a3442e795',
         'basic_block_basic_block_type': kind, '_basic_block_basic_block_type': 'field_66c6a4842e799',
         **({f'basic_block_{kind}_group_icon': '', f'_basic_block_{kind}_group_icon': {'info': 'field_66c6a6d02e79b'}.get(kind, '')} if kind == 'info' else {}),
         f'basic_block_{kind}_group_content': content,
         f'_basic_block_{kind}_group_content': {'info': 'field_66c6a87c2e79d', 'warning': 'field_66c6ae617b671'}[kind],
         f'basic_block_{kind}_group': '', f'_basic_block_{kind}_group': {'info': 'field_66c6a4ec2e79a', 'warning': 'field_66c6ae07e911a'}[kind],
         'basic_block': '', '_basic_block': 'field_66c6a43b2e798'})
GB_PROMO = 'default/gutenb-singlepost-2026-quang-cao-dich-vu'   # GB block 492504 (2026-12-15)
def promo(title, text, link=None):
    """Figma 'VNX Blockquote / Quảng cáo dịch vụ' (1470:46165) → GB block 'SinglePost - 2026 - Quảng cáo dịch vụ'.
    1 template dùng chung; mỗi lần chèn lưu tiêu đề / mô tả / nút riêng (thuộc tính gb-<elid>). Link chưa có → "#"."""
    if link and '<a ' not in text:
        text = text.replace(link, f'<a href="#">{link}</a>', 1)
    add('<!-- wp:' + GB_PROMO + ' ' + j({
        'block_id': bid(), 'gb-qctitl': {'text': title}, 'gb-qctext': {'text': f'<p>{text}</p>'},
        'gb-qcbtn1': {'text': 'Liên hệ ngay!', 'link': {'url': '#', 'type': 'external'}}}) + ' /-->')
GB_CTA = 'default/gutenb-singlepost-2026-banner-cta'   # GB block 492512 (2026-12-15) — Figma Banner 86:38670
CTA_MEDIA = {'the_sang': 'sp26-cta-card-light.webp', 'banner_anh': 'sp26-cta-banner.webp'}
def cta(variant):
    """1 template, 3 variant GB (_gb_current_variant): the_xanh (mặc định) / the_sang / banner_anh. Link chưa có → "#".
    Nội dung chữ để mặc định của template (biên tập viên sửa trong editor); chỉ ghi đè ảnh khi variant không dùng ảnh mặc định."""
    a = {'block_id': bid(), '_gb_current_variant': variant}
    if variant in CTA_MEDIA:
        fn = CTA_MEDIA[variant]; mid = _MED[fn]['id']
        el = {'the_sang': 'ctimg2', 'banner_anh': 'ctimg3'}[variant]
        a[f'gb-{el}'] = {'image': {'id': mid, 'filename': fn, 'size': 'full', 'url': _MED[fn]['url']}}
    if variant == 'banner_anh':
        a['gb-ctbnr3'] = {'link': {'url': '#', 'type': 'external'}}
    else:
        n = {'the_xanh': '1', 'the_sang': '2'}[variant]
        a[f'gb-ctbtn{n}'] = {'text': 'Tăng tốc website ngay →', 'link': {'url': '#', 'type': 'external'}}
    add('<!-- wp:' + GB_CTA + ' ' + j(a) + ' /-->')
GB_CONTACT = 'default/gutenb-singlepost-2026-thong-tin-lien-he'   # GB block 492514 — Figma Paragraph I1524:50940 / 1470:50881
def contact():
    add('<!-- wp:' + GB_CONTACT + ' ' + j({'block_id': bid()}) + ' /-->')
def expert(title, text):
    """Figma '_Expert Tips' → GB Box trích dẫn 2026 (tác giả lấy theo bài)."""
    t = f'<p>{text}</p>'
    add('<!-- wp:default/gutenb-singlepost-2026-box-trich-dan ' + j({
        'block_id': bid(), '_gb_ver_at_insert': '1.1.31', '_gb_ver_at_save': '1.1.31', '_gb_rendering_temp': [],
        '_gb_current_variant': 'box_trick_3', 'gb-mkanin': {'text': t}, 'gb-ntrenq': {'text': title}, 'gb-wguxse': {'text': t}}) + ' /-->')
def snippet(title, items):
    body = '\n\n'.join(li(f'<a href="{href}">{t}</a>') for t, href in items)
    add('<!-- wp:vnx/featured-snippet -->\n<div class="wp-block-vnx-featured-snippet"><!-- wp:heading {"placeholder":"Adding Featured..."} -->\n'
        f'<h2 class="wp-block-heading">{title}</h2>\n<!-- /wp:heading -->\n\n'
        '<!-- wp:list {"ordered":true,"placeholder":"Adding detail featured..."} -->\n'
        f'<ol class="wp-block-list">{body}</ol>\n<!-- /wp:list --></div>\n<!-- /wp:vnx/featured-snippet -->')

TABLE = [('Tài nguyên', 'Được cấp phát tài nguyên (CPU, RAM) riêng biệt và không bị chia sẻ.', 'Sử dụng chung và chia sẻ tài nguyên với nhiều website khác trên cùng một máy chủ.'),
         ('Hiệu suất', 'Hoạt động ổn định, không bị ảnh hưởng bởi hiệu suất của các tài khoản khác.', 'Hiệu suất có thể bị ảnh hưởng bởi các website khác trên cùng máy chủ (“hiệu ứng hàng xóm”).'),
         ('Bảo mật', 'Môi trường được cách ly hoàn toàn, mang lại mức độ bảo mật cao hơn.', 'Khi một website bị tấn công, có nguy cơ ảnh hưởng đến các website khác trên cùng máy chủ.'),
         ('Kiểm soát', 'Cung cấp toàn quyền quản trị (root access), cho phép tùy chỉnh và cài đặt phần mềm theo yêu cầu.', 'Quyền kiểm soát bị giới hạn, chỉ có thể sử dụng các tài nguyên và phần mềm được nhà cung cấp cho phép.'),
         ('Chi phí', 'Chi phí cao hơn Shared Hosting.', 'Chi phí thấp, là giải pháp kinh tế, phù hợp với các website nhỏ.')]
def table():
    head = '<tr><th>Tiêu chí</th><th>S3 Object Storage Lưu Trữ</th><th>S3 Object Storage Tốc Độ</th></tr>'
    rows = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in TABLE)
    add(f'<!-- wp:table -->\n<figure class="wp-block-table"><table class="has-fixed-layout"><thead>{head}</thead><tbody>{rows}</tbody></table></figure>\n<!-- /wp:table -->')

def tbl(head, rows, cls=None):
    """Bảng Gutenberg core/table; cls = biến thể CSS trong article_css.py G10X (vnx-table--card | --compare | --scroll)."""
    th = ''.join(f'<th>{c}</th>' for c in head)
    tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    attrs = (' ' + j({'className': cls})) if cls else ''
    fc = 'wp-block-table' + (f' {cls}' if cls else '')
    add(f'<!-- wp:table{attrs} -->\n<figure class="{fc}"><table class="has-fixed-layout"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></figure>\n<!-- /wp:table -->')

# 3 bảng mẫu Figma (trang Tables 393:28758)
T1_HEAD = ['Gói dịch vụ', 'CPU', 'Domain', 'RAM (GB)', 'NVMe (GB)', 'Giá 1 tháng (Chu kỳ 1 năm)']
T1 = [(f'Hosting Business {i + 1}', *r) for i, r in enumerate([
    ('4', '4', '4', '20', '184,000'), ('4', '4', '6', '30', '274,000'), ('4', '4', '6', '50', '310,000'),
    ('4', '4', '8', '60', '382,000'), ('4', '4', '10', '100', '535,000'), ('10', '10', '12', '100', '580,000')])]
T2_HEAD = ['Tiêu chí', 'S3 Object Storage Lưu Trữ', 'S3 Object Storage Tốc Độ']
T2 = [('Mục đích sử dụng', 'Backup, lưu trữ dữ liệu dài hạn, tài liệu nội bộ', 'Website, hình ảnh, video, media, ứng dụng truy cập cao'),
      ('Đối tượng phù hợp', 'Cá nhân, doanh nghiệp cần tối ưu chi phí lưu trữ', 'Doanh nghiệp, nền tảng media, Big Data, IoT'),
      ('Network', '100 Mbps shared', '10 Gbps'),
      ('Data Transfer', 'Không giới hạn', 'Miễn phí 10 lần dung lượng Storage/tháng'),
      ('Request', 'Không giới hạn', 'Miễn phí 103,68 triệu request/tháng'),
      ('Cách mua', 'Chọn gói dung lượng cố định', 'Tùy chỉnh dung lượng theo nhu cầu')]
T3_HEAD = ['Dòng máy chủ', 'AMD EPYC 4364P', 'E5-2696 v4', 'Gold 6148', 'E3-1270 v3', 'E3-1270 v6', 'E3-1285 v6', 'E-2274G', 'W-1250P', 'E-2286G']
T3 = [('CPU', 'AMD EPYC 4364P 8C/16T 4.5GHz', '2 x Intel Xeon E5-2696v4', '2 x Intel Xeon Gold 6148', 'E3-1270 v3 3.5 Ghz', 'E3-1270 v6 3.8 Ghz',
       'E3-1285 v6 4.1 Ghz', 'E-2274G 4.0 Ghz', 'W-1250P 4.1 Ghz', 'E-2286G 4.0 Ghz'),
      ('RAM', '64GB DDR5', '64GB DDR4', '64GB DDR4', '32GB DDR3', *['32GB DDR4'] * 5),
      ('Ổ Cứng', '2 x 960GB NVMe RAID 1', '2 x 500GB SSD RAID 1', '2 x 960GB NVMe U2 RAID 1', '240GB SSD', '240GB SSD', *['500GB NVMe'] * 4),
      ('Băng thông trong nước', '400 Mbps', *['200 Mbps'] * 8),
      ('Băng thông quốc tế', *['20 Mbps'] * 9),
      ('Datacenter', *['VNPT'] * 9),
      ('Phí khởi tạo', *['Miễn phí'] * 9),
      ('Remote Support', *['No'] * 9)]

# ─────────────────────────── nội dung theo thứ tự Figma (body 1470:46017)
p('VPS là máy chủ ảo được tạo ra bằng cách phân chia tài nguyên từ một máy chủ vật lý thành nhiều môi trường độc lập, giúp người dùng toàn quyền quản lý và cài đặt như trên máy chủ riêng. Nhờ tính linh hoạt, hiệu năng ổn định và chi phí tối ưu, VPS trở thành giải pháp lưu trữ lý tưởng cho doanh nghiệp và cá nhân phát triển website, ứng dụng hoặc hệ thống trực tuyến. Trong bài viết này, bằng kinh nghiệm hơn 10 năm làm việc với hàng chục nghìn khách hàng sử dụng VPS Vietnix, mình sẽ giúp bạn hiểu rõ VPS là gì, nguyên lý hoạt động và lý do vì sao VPS được xem là lựa chọn thay thế hoàn hảo cho máy chủ vật lý truyền thống.')

kp_item = '<li><b>Cách thay đổi VPN trên PC, Laptop: </b>Biết cách cài đặt và sử dụng VPN để đổi địa chỉ IP an toàn, dễ dàng trên máy tính.</li>'
add('<!-- wp:default/gutenb-single-post-2025-key-points ' + j({
    'block_id': bid(), '_gb_ver_at_insert': '1.1.31', '_gb_ver_at_save': '1.1.31', '_gb_rendering_temp': [],
    'gb-brkyar': {'text': 'Những điểm chính'}, 'gb-kjwgyv': {'text': f'<ul>{kp_item}{kp_item}</ul>'}}) + ' /-->')

h('VPS là gì?')
p('VPS (Virtual Private Server) là máy chủ ảo được tạo ra bằng cách phân chia một máy chủ vật lý thành nhiều máy chủ ảo riêng biệt bằng công nghệ ảo hóa. Mỗi VPS hoạt động như một máy chủ độc lập, có hệ điều hành riêng, tài nguyên (CPU, RAM, ổ cứng, IP) riêng và toàn quyền quản trị.')
img(I1, 'VPS là được tạo ra bằng cách chia một máy chủ vật lý thành nhiều không gian lưu trữ ảo riêng biệt với công nghệ ảo hóa.')
p('Để dễ hình dung, nếu Shared Hosting giống như bạn thuê một phòng trong ký túc xá, dùng chung nhiều tiện ích, thì VPS giống như bạn thuê một căn hộ riêng trong tòa nhà chung cư. Bạn có không gian riêng, tự do sắp xếp (cài đặt phần mềm), có chìa khóa riêng (quyền root/administrator) và ít bị ảnh hưởng bởi “hàng xóm” (các VPS khác) dù vẫn ở chung một “tòa nhà” (máy chủ vật lý). Tính riêng biệt này giúp giảm thiểu ảnh hưởng chéo so với Shared Hosting.')
promo('Dịch vụ VPS', 'Nếu bạn đang muốn trải nghiệm hiệu năng mạnh mẽ, khả năng tùy chỉnh cao nhưng vẫn tối ưu chi phí, dịch vụ VPS tại Vietnix chính là lựa chọn đáng cân nhắc. Vietnix cung cấp đa dạng gói <a href="#">VPS</a> với cấu hình linh hoạt, tốc độ ổn định, thời gian uptime cao cùng hệ thống hạ tầng hiện đại. Bên cạnh đó, đội ngũ kỹ thuật hỗ trợ 24/7 giúp bạn dễ dàng triển khai và vận hành máy chủ mà không cần am hiểu sâu về kỹ thuật. Đây là giải pháp hoàn hảo cho cá nhân, doanh nghiệp nhỏ và các dự án web muốn tối ưu hiệu suất với chi phí hợp lý.')

h('Nguyên lý hoạt động của máy chủ ảo Virtual Private Server là gì?')
p('Chức năng chính của máy chủ ảo (VPS) là lưu trữ các tệp tin và cơ sở dữ liệu cần thiết cho một trang web. Khi người dùng truy cập website, trình duyệt sẽ gửi một yêu cầu đến máy chủ, sau đó máy chủ phản hồi bằng cách gửi lại các tệp tin cần thiết thông qua Internet. Về bản chất, dịch vụ lưu trữ VPS cung cấp cho người dùng một máy chủ ảo, hoạt động như một máy chủ vật lý độc lập.')
p('Một VPS được cô lập hoàn toàn so với các người dùng khác trên cùng máy chủ vật lý ở cấp độ hệ điều hành. Nguyên lý này tương tự như việc tạo các phân vùng trên một máy tính để cài đặt và vận hành song song nhiều hệ điều hành (ví dụ: Windows và Linux) mà không cần khởi động lại thiết bị.')
p('Sử dụng VPS cho phép người dùng triển khai website của mình trong một môi trường được cô lập và bảo mật, với nguồn tài nguyên (bộ nhớ, dung lượng đĩa, lõi CPU,…) được cấp phát riêng và không phải chia sẻ với người dùng khác. Dịch vụ lưu trữ VPS mang lại cho người dùng quyền truy cập cấp cao nhất (root access), tương tự như khi sở hữu một máy chủ riêng (dedicated server), nhưng với chi phí tối ưu hơn đáng kể.')
img(I2, 'Hình minh họa nguyên lý hoạt động của máy chủ ảo VPS')

snippet('Có các loại dịch vụ lưu trữ VPS nào?', [
    ('Phân loại theo mức độ quản trị (Managed vs. Unmanaged)', '#phan-loai-theo-muc-do-quan-tri'),
    ('Phân loại theo công nghệ ảo hóa', '#'), ('Phân loại theo loại ổ cứng', '#'),
    ('Phân loại theo hệ điều hành', '#phan-loai-theo-he-dieu-hanh')])
h('1. Phân loại theo mức độ quản trị (Managed vs. Unmanaged)', 3, 'phan-loai-theo-muc-do-quan-tri')
p('Đây là cách phân loại phổ biến, dựa trên mức độ hỗ trợ kỹ thuật và trách nhiệm quản lý máy chủ của nhà cung cấp.')
sub = ul(['<strong>Mô tả:</strong> Nhà cung cấp dịch vụ sẽ đảm nhiệm hầu hết các công việc quản trị máy chủ như cài đặt ban đầu, cập nhật hệ điều hành, vá lỗi bảo mật, theo dõi hệ thống và sao lưu dữ liệu.',
          '<strong>Đối tượng:</strong> Phù hợp với những người không có nhiều kiến thức kỹ thuật, các doanh nghiệp muốn tập trung vào việc kinh doanh thay vì lo lắng về quản trị máy chủ.',
          '<strong>Ưu điểm:</strong> Tiết kiệm thời gian, an tâm về mặt kỹ thuật, nhận được sự hỗ trợ chuyên nghiệp.',
          '<strong>Nhược điểm:</strong> Chi phí cao hơn và có thể bị giới hạn một số quyền tùy chỉnh sâu.'])
add(ul([li('<strong>Managed VPS (VPS có quản trị):</strong>', sub)], raw=True))
img(I3, 'Hình minh họa nguyên lý hoạt động của máy chủ ảo VPS')
promo('Dịch vụ VPS SSD', 'Nâng tầm hiệu suất website với VPS SSD tốc độ cao từ Vietnix. Tận hưởng tốc độ tải trang vượt trội, hiệu suất ổn định và khả năng mở rộng linh hoạt. Bạn hoàn toàn an tâm với dữ liệu được backup tự động hàng tuần và đội ngũ hỗ trợ chuyên nghiệp 24/7. Đăng ký ngay để bứt phá và mang lại trải nghiệm tốt cho người dùng.', 'VPS SSD')
h('1.1. Phân loại theo hệ điều hành', 4, 'phan-loai-theo-he-dieu-hanh')
add(ul(['List item', 'List item']))
img(I4, 'Minh họa cấu hình VPS tối ưu')
expert('Kinh nghiệm lựa chọn VPS từ chuyên gia', 'Việc lựa chọn loại VPS nào phụ thuộc hoàn toàn vào nhu cầu sử dụng, ngân sách và trình độ kỹ thuật của bạn. Ví dụ, nếu không chuyên về quản trị máy chủ, hãy ưu tiên Managed VPS để được hỗ trợ. Về hiệu năng, ổ cứng SSD là tiêu chuẩn cho hầu hết nhu cầu, trong khi NVMe dành cho các ứng dụng đòi hỏi tốc độ cực cao. Hãy phân tích kỹ lưỡng để tìm ra giải pháp tối ưu, cân bằng giữa chi phí và hiệu quả cho dự án.')

h('Ưu nhược điểm khi sử dụng VPS')
PROS = ['Khởi tạo nhanh chóng: Thời gian triển khai một máy chủ ảo (VPS) rất ngắn, thường chỉ mất vài phút để hoàn tất quá trình cài đặt và đưa vào sử dụng.',
        'Bảo mật cao: An ninh được tăng cường nhờ cơ chế hoạt động trong một môi trường được cô lập hoàn toàn so với các VPS khác trên cùng một máy chủ vật lý.',
        'Hoạt động độc lập: Mỗi VPS vận hành như một máy chủ riêng biệt, với hệ điều hành và tài nguyên (CPU, RAM, ổ cứng) được cấp phát riêng.',
        'Chi phí tối ưu: Chi phí đầu tư thấp hơn đáng kể so với việc thuê máy chủ vật lý riêng (Dedicated Server), giúp tối ưu hóa ngân sách hiệu quả.',
        'Quản trị từ xa linh hoạt: Cung cấp khả năng quản trị từ xa thông qua kết nối Internet, cho phép truy cập và điều khiển máy chủ từ bất kỳ địa điểm nào.',
        'Dễ dàng sao lưu và di chuyển: Việc sao lưu (backup) và di chuyển (migrate) toàn bộ máy chủ ảo giữa các hệ thống vật lý khác nhau được thực hiện một cách thuận lợi.',
        'Linh hoạt trong việc sử dụng tài nguyên: Cho phép mở rộng và cấu hình linh hoạt. Người dùng có thể dễ dàng mua thêm VPS mới hoặc nâng cấp tài nguyên khi nhu cầu thay đổi.']
CONS = ['Phụ thuộc vào máy chủ vật lý: Sự ổn định của VPS phụ thuộc trực tiếp vào máy chủ vật lý chứa nó. Nếu máy chủ vật lý gặp sự cố (về phần cứng, mạng), tất cả các máy chủ ảo hoạt động trên đó đều sẽ bị ảnh hưởng.',
        'Hiệu năng bị giới hạn: Hiệu năng của VPS có thể không tương đương với một máy chủ vật lý chuyên dụng có cấu hình tương tự. Do phải chia sẻ tài nguyên phần cứng và chịu một phần chi phí hiệu năng cho lớp ảo hóa (virtualization overhead), hiệu suất có thể không đạt mức tối đa.']
cd = {'heading_left': 'Ưu điểm', '_heading_left': 'field_64c71698a82b9', 'heading_right': 'Nhược điểm', '_heading_right': 'field_64c716f9a82ba',
      'heading_html_tag': 'div', '_heading_html_tag': 'field_64c7170ca82bb',
      'content_left_icon': '', '_content_left_icon': 'field_64c7184ba82be', 'content_left_bgr': '#F3FFF4', '_content_left_bgr': 'field_64c71bf2f9092'}
for i, t in enumerate(PROS):
    cd[f'content_left_content_{i}_cnt'] = t; cd[f'_content_left_content_{i}_cnt'] = 'field_64c71a23a82c2'
cd.update({'content_left_content': len(PROS), '_content_left_content': 'field_64c71900a82bf', 'content_left': '', '_content_left': 'field_64c71787a82bc',
           'content_right_icon': '', '_content_right_icon': 'field_64c719c4a82c1', 'content_right_bgr': '#FFF3F3', '_content_right_bgr': 'field_64c71c3ff9093'})
for i, t in enumerate(CONS):
    cd[f'content_right_content_{i}_cnt'] = t; cd[f'_content_right_content_{i}_cnt'] = 'field_64c71a60a82c4'
cd.update({'content_right_content': len(CONS), '_content_right_content': 'field_64c71a58a82c3', 'content_right': '', '_content_right': 'field_64c7193fa82c0'})
add('<!-- wp:nvx/compare-block ' + j({'name': 'nvx/compare-block', 'data': cd, 'mode': 'preview'}) + ' /-->')
expert('Ví dụ từ chuyên gia', 'Ví dụ cho bạn dễ hiểu ưu điểm của VPS, một doanh nghiệp đang vận hành ứng dụng trên hệ điều hành Windows và phát sinh nhu cầu triển khai một dịch vụ khác trên nền tảng Linux. Với VPS, họ có thể nhanh chóng khởi tạo một máy chủ ảo Linux mới trên cùng hệ thống, thay vì phải đầu tư thêm một máy chủ vật lý thứ hai gây tốn kém.')

CMP = [('VPS và Shared Hosting', '#vps-va-shared-hosting'), ('VPS và Dedicated Server', '#'), ('VPS và Cloud Server', '#vps-va-cloud-server')]
snippet('So sánh VPS với các loại hình lưu trữ khác', CMP)
table()
basic('warning', '<p>Khi thực hiện các thao tác trên VPS, bạn cần lưu ý một số điểm quan trọng sau:</p><ul><li>Luôn backup dữ liệu trước khi thay đổi cấu hình hệ thống.</li><li>Không chạy các lệnh với quyền root nếu không cần thiết.</li><li>Kiểm tra kỹ cú pháp lệnh trước khi thực thi để tránh lỗi không mong muốn.</li></ul>')
expert('Kết luận từ chuyên gia', 'VPS cung cấp hiệu suất, bảo mật và khả năng kiểm soát vượt trội so với Shared Hosting. Đây là lựa chọn phù hợp cho các website quy mô vừa và lớn hoặc các dự án yêu cầu tùy chỉnh chuyên sâu.')
promo('Dịch vụ Hosting', 'Nếu Shared Hosting là giải pháp bạn đang tìm kiếm vì chi phí hợp lý và phù hợp cho các website nhỏ, hãy tham khảo ngay dịch vụ Web Hosting tại Vietnix. Vietnix sẽ nâng tầm hosting chia sẻ bằng nền tảng 100% ổ cứng NVMe và công nghệ LiteSpeed, mang lại tốc độ vượt trội. Với cam kết uptime 99.9% và hỗ trợ 24/7, website của bạn sẽ luôn hoạt động ổn định và được bảo vệ toàn diện.', 'Web Hosting')
h('VPS và Shared Hosting', 3, 'vps-va-shared-hosting')
table()
expert('Nhận định từ chuyên gia', 'VPS là giải pháp cân bằng giữa chi phí và hiệu suất, có khả năng mở rộng linh hoạt, phù hợp với doanh nghiệp vừa và nhỏ. Trong khi đó, Dedicated Server cung cấp hiệu suất và mức độ kiểm soát cao, là lựa chọn tối ưu cho các hệ thống lớn đòi hỏi tài nguyên chuyên dụng và bảo mật nghiêm ngặt.')
promo('Dịch vụ thuê máy chủ', 'Khi VPS không còn đủ đáp ứng nhu cầu về hiệu suất và tài nguyên, đã đến lúc nâng cấp lên Máy chủ vật lý riêng (Dedicated Server). Với dịch vụ thuê máy chủ tại Vietnix, doanh nghiệp bạn sẽ sở hữu 100% tài nguyên của một máy chủ vật lý độc lập, đảm bảo hiệu suất ở mức cao và ổn định. Bạn có toàn quyền kiểm soát cả phần cứng và phần mềm, lý tưởng cho các hệ thống lớn, website thương mại điện tử có lưu lượng truy cập khổng lồ hoặc cơ sở dữ liệu đòi hỏi bảo mật cao. Hãy tham khảo ngay dịch vụ thuê máy chủ vật lý của Vietnix để khai thác sức mạnh hạ tầng chuyên biệt cho doanh nghiệp của bạn.', 'dịch vụ thuê máy chủ')
h('VPS và Cloud Server', 3, 'vps-va-cloud-server')
table()
add('<!-- wp:embed {"url":"https://www.youtube.com/watch?v=RCVdZCz3Uys","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"} -->\n'
    '<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">\n'
    'https://www.youtube.com/watch?v=RCVdZCz3Uys\n</div><figcaption class="wp-element-caption">Vietnix – Nhà cung cấp VPS tốt tại Việt Nam</figcaption></figure>\n<!-- /wp:embed -->')
expert('Kinh nghiệm từ chuyên gia', 'VPS là lựa chọn phù hợp cho các dự án và website quy mô vừa và nhỏ, yêu cầu quyền kiểm soát cao với chi phí hợp lý. Ngược lại, Cloud Server là giải pháp lý tưởng cho các hệ thống lớn, đòi hỏi khả năng mở rộng linh hoạt, độ ổn định và tính sẵn sàng vượt trội. Để đáp ứng những yêu cầu cao hơn nữa, bạn có thể tham khảo giải pháp Enterprise Cloud. Đây là nền tảng IaaS thế hệ mới, cho phép bạn tự tạo và quản lý nhiều VPS và Cloud Server trên một cụm tài nguyên riêng biệt, mang lại hiệu năng đỉnh cao với CPU AMD EPYC &amp; NVMe, hỗ trợ DevOps qua API và khởi tạo máy chủ tức thì chỉ trong 30 giây với chi phí hoàn toàn minh bạch.')

snippet('Các thông số cần quan tâm khi mua VPS là gì?', CMP)
p('Để lựa chọn một dịch vụ máy chủ ảo (VPS) phù hợp, việc nắm rõ các thông số kỹ thuật cơ bản là rất quan trọng. Điều này giúp đảm bảo dịch vụ được chọn vừa đáp ứng nhu cầu sử dụng, vừa có chi phí tối ưu.')
cta('the_xanh')   # Banner CTA Type=2 Default
h('Bảng giá Hosting Business', 3, 'bang-gia-hosting-business')
tbl(T1_HEAD, T1, 'vnx-table--card')
h('So sánh S3 Object Storage', 3, 'so-sanh-s3-object-storage')
tbl(T2_HEAD, T2, 'vnx-table--compare')
h('Cấu hình máy chủ vật lý', 3, 'cau-hinh-may-chu-vat-ly')
tbl(T3_HEAD, T3, 'vnx-table--scroll')
add('<!-- wp:code -->\n<pre class="wp-block-code"><code>sudo apt update\nsudo apt install nginx\nnginx -v</code></pre>\n<!-- /wp:code -->')  # core/code: J9 (nút Copy) + CSS G12 chỉ nhận pre.wp-block-code
p('Sau khi cài xong, chạy lệnh <code>nginx -v</code> để kiểm tra phiên bản và <code>systemctl status nginx</code> để xem trạng thái dịch vụ. File cấu hình chính nằm tại <code>/etc/nginx/nginx.conf</code>.')  # inline code — CSS G14 (Figma 870:29262)
cta('the_sang')
contact()

# FAQ — Figma chỉ có câu trả lời cho câu 2 (đang mở); 4 câu còn lại Figma để đóng, không có nội dung →
# câu trả lời ngắn do agent viết (đánh dấu trong báo cáo để biên tập viên thay).
FAQ = [('Khi nào nên nâng cấp VPS thay vì chỉ tối ưu cấu hình?', 'Khi đã tối ưu cache, mã nguồn và database nhưng CPU, RAM hoặc I/O vẫn thường xuyên chạm ngưỡng vào giờ cao điểm, bạn nên nâng cấp gói VPS để có thêm tài nguyên.'),
       ('Tối ưu cache có giúp website WordPress nhanh hơn không?', 'Có. Cache giúp giảm số lần xử lý lại cùng một nội dung, giảm tải cho PHP và database. Tuy nhiên, cần kiểm tra plugin, theme và truy vấn database để đạt hiệu quả ổn định hơn.'),
       ('Nên theo dõi chỉ số nào khi vận hành VPS?', 'Các chỉ số quan trọng gồm mức sử dụng CPU, RAM, dung lượng và tốc độ đọc/ghi ổ cứng, băng thông mạng và thời gian phản hồi của website.'),
       ('Có cần kỹ thuật viên hỗ trợ khi tối ưu VPS không?', 'Nếu bạn chưa quen quản trị máy chủ Linux, nên có kỹ thuật viên hỗ trợ hoặc chọn VPS có quản trị (Managed VPS) để tránh cấu hình sai.'),
       ('Vietnix có hỗ trợ tư vấn cấu hình VPS phù hợp không?', 'Có. Bạn có thể liên hệ đội ngũ Vietnix qua hotline 1800 1093 hoặc email sales@vietnix.vn để được tư vấn cấu hình VPS phù hợp với nhu cầu.')]
t0 = int(time.time() * 1000)
qs = [{'id': f'faq-question-{t0 + i}', 'title': q, 'content': a, 'visible': True} for i, (q, a) in enumerate(FAQ)]
items = ''.join(f'<div class="rank-math-faq-item"><h3 class="rank-math-question">{x["title"]}</h3><div class="rank-math-answer">{x["content"]}</div></div>' for x in qs)
add('<!-- wp:rank-math/faq-block ' + j({'questions': qs}) + ' -->\n'
    f'<div class="wp-block-rank-math-faq-block">{items}</div>\n<!-- /wp:rank-math/faq-block -->')
cta('banner_anh')   # Banner CTA Type=1

p('Hy vọng bài viết đã giúp bạn hiểu rõ VPS là gì và các khía cạnh xoay quanh nó. Đây là giải pháp lưu trữ mạnh mẽ, cân bằng hoàn hảo giữa chi phí, hiệu năng và quyền kiểm soát, đặc biệt phù hợp khi bạn đã vượt qua giới hạn của shared hosting. Chúc bạn chọn được dịch vụ VPS tối ưu.')
links = ['VPN Gateway là gì? Đặc điểm & lợi ích của VPN Gateway', 'HMA VPN là gì? Hướng dẫn tải và cài đặt HMA VPN nhanh chóng',
         'ZenMate VPN Free VPN on Chrome – Hướng dẫn tải và sử dụng chi tiết', 'Cách cài đặt và sử dụng SoftEther VPN Client đơn giản nhất hiện nay']
ud = {'block_type': 'urls', '_block_type': 'field_66c6a3442e795', 'url_list_block_title': 'Mọi người cũng xem:', '_url_list_block_title': 'field_66c6ab6ef29a5',
      'url_list_block_icon': '', '_url_list_block_icon': 'field_66c6a9a22e7a3'}
for i, t in enumerate(links):
    ud[f'url_list_block_links_{i}_link'] = {'title': t, 'url': '#', 'target': ''}; ud[f'_url_list_block_links_{i}_link'] = 'field_66c6aa052e7a5'
    ud[f'url_list_block_links_{i}_rel'] = ''; ud[f'_url_list_block_links_{i}_rel'] = 'field_66c6df017a208'
ud.update({'url_list_block_links': len(links), '_url_list_block_links': 'field_66c6a9be2e7a4', 'url_list_block': '', '_url_list_block': 'field_66c6a9802e7a2'})
nvx(ud)

content = '\n\n'.join(out) + '\n'
open('../scratch/sp2026/post2/content.html' if sp26site.STAG else f'../scratch/sp2026/post2/content-{sp26site.HOST}.html', 'w').write(content)
print('blocks', len(out), 'chars', len(content))
