# Tối ưu Google Performance Max và Google Merchant Center Feed

> **Nhóm chuyên môn:** Quảng cáo Trả phí Đa kênh (Paid Ads & Growth) | **Kho độc lập:** `vbc-official/ads-google-pmax-merchant-feed` | **Giấy phép:** MIT

Hướng dẫn chuẩn hóa dữ liệu sản phẩm trên Google Merchant Center (GMC) và cấu trúc chiến dịch Google Performance Max (PMax) theo nhóm lợi nhuận/tồn kho, phân bổ Asset Groups và Audience Signals hiệu quả.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Tối ưu Google Performance Max và Google Merchant Center Feed** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp Thương mại Điện tử / Bán lẻ đa SKU chạy Google Shopping hoặc PMax nhưng ROAS thấp, sản phẩm bán chạy không được phân phối.
- Tài khoản Google Merchant Center gặp lỗi từ chối sản phẩm (Disapproved), thiếu thuộc tính GTIN/MPN, hoặc tiêu đề sản phẩm quá sơ sài.
- Chạy PMax bị tình trạng 'ăn' hết lượt tìm kiếm tên thương hiệu (Brand Search) để làm đẹp chỉ số ROAS ảo.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ads-google-pmax-merchant-feed` để thực hiện: Tối ưu Google Performance Max và Google Merchant Center Feed."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Tối ưu Google Performance Max và Google Merchant Center Feed."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Tối ưu Google Performance Max và Google Merchant Center Feed."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Chuẩn dữ liệu Google Merchant Center Product Data Specification (id, title, description, link, image_link, price, availability, brand, gtin/identifier_exists, google_product_category).
- Kiến trúc Google Performance Max (Search, Shopping, YouTube, Display, Discover, Gmail) và cơ chế Asset Group + Audience Signals + Search Themes.
- Chính sách Google Shopping: tính nhất quán giá và tồn kho giữa Feed và Landing Page, chính sách hoàn trả và vận chuyển minh bạch.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Nguồn Feed sản phẩm & Nền tảng Web** | Số lượng SKU, nền tảng (Shopify, Haravan, Sapo, WooCommerce, Google Sheet) và trạng thái GMC hiện tại. |
| **Dữ liệu lợi nhuận & Hiệu suất SKU** | Phân loại SKU theo biên lợi nhuận (Cao/Trung bình/Thấp) hoặc nhóm Best-seller vs Zombie SKU. |
| **Tài sản sáng tạo (Assets)** | Ảnh vuông/ngang/dọc chất lượng cao, video sản phẩm (tối thiểu 1 video để PMax không tự ghép slide ảnh kém đẹp), logo. |
| **Mục tiêu ROAS & Ngân sách** | Target ROAS mong muốn, ngân sách ngày và danh sách từ khóa thương hiệu (Brand Keywords) cần kiểm soát. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Nguồn Feed sản phẩm & Nền tảng Web": "<Số lượng SKU, nền tảng (Shopify, Haravan, Sapo, >",
  "Dữ liệu lợi nhuận & Hiệu suất SKU": "<Phân loại SKU theo biên lợi nhuận (Cao/Trung bìn>",
  "Tài sản sáng tạo (Assets)": "<Ảnh vuông/ngang/dọc chất lượng cao, video sản ph>",
  "Mục tiêu ROAS & Ngân sách": "<Target ROAS mong muốn, ngân sách ngày và danh sá>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra sức khỏe Google Merchant Center và sửa lỗi Feed
  - Xử lý triệt để các lỗi Disapproved/Account Suspension (kiểm tra chính sách vận chuyển, đổi trả, thông tin liên hệ trên footer website và đồng bộ giá/tồn kho).
  - Kích hoạt Automatic Item Updates cho giá và tồn kho để tránh lệch dữ liệu khi web chạy Flash Sale.

### Bước 2: Tối ưu hóa Tiêu đề (Product Title) và Custom Labels trong Feed
  - Viết lại Product Title theo công thức chuẩn SEO Shopping: [Thương hiệu] + [Loại sản phẩm chính] + [Thuộc tính nổi bật: Chất liệu/Dung tích/Model] + [Màu sắc/Kích thước] trong 70 ký tự đầu.
  - Gắn `custom_label_0` đến `custom_label_4` để phân loại sản phẩm theo Biên lợi nhuận (High/Low Margin), Nhóm bán chạy (Hero/Zombie) hoặc Mùa vụ.

### Bước 3: Phân nhóm chiến dịch PMax theo hiệu suất và biên lợi nhuận
  - Tách riêng chiến dịch PMax cho nhóm Hero SKUs (chiếm 80% doanh thu) với Target ROAS riêng, không nhồi chung với hàng trăm SKU ít lượt tìm khiến ngân sách bị phân tán.
  - Tạo một chiến dịch PMax 'Catch-all / Zombie' với ngân sách nhỏ để đánh thức các SKU chưa có lượt hiển thị.

### Bước 4: Cài đặt Asset Groups, Audience Signals và Search Themes
  - Cung cấp đầy đủ Headlines, Descriptions, Images (1:1, 1.91:1, 4:5) và tự tải lên Video dọc/ngang chất lượng thay vì để Google tự tạo video.
  - Nạp Audience Signals từ tệp Customer Match (khách đã mua), Website Visitors và Custom Segments (từ khóa đối thủ/sản phẩm) + tối đa 25 Search Themes/Asset Group.

### Bước 5: Loại trừ Brand Keywords và kiểm soát rò rỉ ngân sách Display/Video
  - Thêm Brand Exclusions ở cấp chiến dịch PMax (hoặc tách Search Brand riêng) để đo lường đúng hiệu quả tăng trưởng khách hàng mới (New Customer Acquisition).
  - Theo dõi báo cáo Placement & Search Term Insights định kỳ để loại trừ các kênh/ứng dụng rác ở cấp tài khoản.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Cấu trúc Product Title tối ưu: Brand + Product Type + Key Attribute + Variant (tối đa 150 ký tự, 70 ký tự đầu quyết định CTR trên Shopping).
- Ngân sách tối thiểu cho 1 chiến dịch PMax: >= 3x-5x CPA mục tiêu/ngày để đủ dữ liệu chạy qua 6 kênh hiển thị.
- Tỷ lệ sản phẩm được duyệt (Approved Products) trên GMC phải đạt >= 95% trước khi đẩy ngân sách lớn.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Để tiêu đề sản phẩm trên GMC chỉ có tên mã nội bộ (ví dụ: 'SP-001 Áo Xinh') không chứa từ khóa người dùng tìm kiếm.
- [!] Không loại trừ Brand Keywords trong PMax, dẫn đến PMax tự nhận công từ người tìm tên shop để báo ROAS 10x-20x ảo.
- [!] Không cung cấp video trong Asset Group khiến Google tự động tạo slideshow ảnh vỡ nét kèm nhạc nền kém chuyên nghiệp phát trên YouTube.

### Checklist đầu ra bắt buộc
- [ ] Bảng quy chuẩn tối ưu Product Title, Description và Custom Labels cho Google Merchant Center Feed.
- [ ] Sơ đồ phân tách chiến dịch PMax theo nhóm SKU (Hero / Margin / Catch-all).
- [ ] Bộ Asset Group đầy đủ (Text, Ảnh đa tỷ lệ, Video, Audience Signals, Search Themes).
- [ ] Checklist kiểm soát GMC (Shipping/Return policy, Brand Exclusion, Conversion Value tracking).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ads-google-pmax-merchant-feed.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ads-google-pmax-merchant-feed` (Windows) hoặc `~/.gemini/config/plugins/ads-google-pmax-merchant-feed` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ads-google-pmax-merchant-feed/` vào `.agents/skills/ads-google-pmax-merchant-feed` hoặc `.claude/skills/ads-google-pmax-merchant-feed`.

### Cấu trúc tệp trong Repository
```text
ads-google-pmax-merchant-feed/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ads-google-pmax-merchant-feed/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
