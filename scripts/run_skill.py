#!/usr/bin/env python3
"""Python runner and input validator for ads-google-pmax-merchant-feed."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "133",
  "slug": "ads-google-pmax-merchant-feed",
  "title": "Tối ưu Google Performance Max và Google Merchant Center Feed",
  "description": "Hướng dẫn chuẩn hóa dữ liệu sản phẩm trên Google Merchant Center (GMC) và cấu trúc chiến dịch Google Performance Max (PMax) theo nhóm lợi nhuận/tồn kho, phân bổ Asset Groups và Audience Signals hiệu quả.",
  "category": "Quảng cáo Trả phí Đa kênh (Paid Ads & Growth)",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Nguồn Feed sản phẩm & Nền tảng Web",
      "detail": "Số lượng SKU, nền tảng (Shopify, Haravan, Sapo, WooCommerce, Google Sheet) và trạng thái GMC hiện tại."
    },
    {
      "field": "Dữ liệu lợi nhuận & Hiệu suất SKU",
      "detail": "Phân loại SKU theo biên lợi nhuận (Cao/Trung bình/Thấp) hoặc nhóm Best-seller vs Zombie SKU."
    },
    {
      "field": "Tài sản sáng tạo (Assets)",
      "detail": "Ảnh vuông/ngang/dọc chất lượng cao, video sản phẩm (tối thiểu 1 video để PMax không tự ghép slide ảnh kém đẹp), logo."
    },
    {
      "field": "Mục tiêu ROAS & Ngân sách",
      "detail": "Target ROAS mong muốn, ngân sách ngày và danh sách từ khóa thương hiệu (Brand Keywords) cần kiểm soát."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra sức khỏe Google Merchant Center và sửa lỗi Feed",
      "actions": [
        "Xử lý triệt để các lỗi Disapproved/Account Suspension (kiểm tra chính sách vận chuyển, đổi trả, thông tin liên hệ trên footer website và đồng bộ giá/tồn kho).",
        "Kích hoạt Automatic Item Updates cho giá và tồn kho để tránh lệch dữ liệu khi web chạy Flash Sale."
      ]
    },
    {
      "stepTitle": "Tối ưu hóa Tiêu đề (Product Title) và Custom Labels trong Feed",
      "actions": [
        "Viết lại Product Title theo công thức chuẩn SEO Shopping: [Thương hiệu] + [Loại sản phẩm chính] + [Thuộc tính nổi bật: Chất liệu/Dung tích/Model] + [Màu sắc/Kích thước] trong 70 ký tự đầu.",
        "Gắn `custom_label_0` đến `custom_label_4` để phân loại sản phẩm theo Biên lợi nhuận (High/Low Margin), Nhóm bán chạy (Hero/Zombie) hoặc Mùa vụ."
      ]
    },
    {
      "stepTitle": "Phân nhóm chiến dịch PMax theo hiệu suất và biên lợi nhuận",
      "actions": [
        "Tách riêng chiến dịch PMax cho nhóm Hero SKUs (chiếm 80% doanh thu) với Target ROAS riêng, không nhồi chung với hàng trăm SKU ít lượt tìm khiến ngân sách bị phân tán.",
        "Tạo một chiến dịch PMax 'Catch-all / Zombie' với ngân sách nhỏ để đánh thức các SKU chưa có lượt hiển thị."
      ]
    },
    {
      "stepTitle": "Cài đặt Asset Groups, Audience Signals và Search Themes",
      "actions": [
        "Cung cấp đầy đủ Headlines, Descriptions, Images (1:1, 1.91:1, 4:5) và tự tải lên Video dọc/ngang chất lượng thay vì để Google tự tạo video.",
        "Nạp Audience Signals từ tệp Customer Match (khách đã mua), Website Visitors và Custom Segments (từ khóa đối thủ/sản phẩm) + tối đa 25 Search Themes/Asset Group."
      ]
    },
    {
      "stepTitle": "Loại trừ Brand Keywords và kiểm soát rò rỉ ngân sách Display/Video",
      "actions": [
        "Thêm Brand Exclusions ở cấp chiến dịch PMax (hoặc tách Search Brand riêng) để đo lường đúng hiệu quả tăng trưởng khách hàng mới (New Customer Acquisition).",
        "Theo dõi báo cáo Placement & Search Term Insights định kỳ để loại trừ các kênh/ứng dụng rác ở cấp tài khoản."
      ]
    }
  ],
  "rules": [
    "Cấu trúc Product Title tối ưu: Brand + Product Type + Key Attribute + Variant (tối đa 150 ký tự, 70 ký tự đầu quyết định CTR trên Shopping).",
    "Ngân sách tối thiểu cho 1 chiến dịch PMax: >= 3x-5x CPA mục tiêu/ngày để đủ dữ liệu chạy qua 6 kênh hiển thị.",
    "Tỷ lệ sản phẩm được duyệt (Approved Products) trên GMC phải đạt >= 95% trước khi đẩy ngân sách lớn."
  ],
  "pitfalls": [
    "Để tiêu đề sản phẩm trên GMC chỉ có tên mã nội bộ (ví dụ: 'SP-001 Áo Xinh') không chứa từ khóa người dùng tìm kiếm.",
    "Không loại trừ Brand Keywords trong PMax, dẫn đến PMax tự nhận công từ người tìm tên shop để báo ROAS 10x-20x ảo.",
    "Không cung cấp video trong Asset Group khiến Google tự động tạo slideshow ảnh vỡ nét kèm nhạc nền kém chuyên nghiệp phát trên YouTube."
  ],
  "checklist": [
    "Bảng quy chuẩn tối ưu Product Title, Description và Custom Labels cho Google Merchant Center Feed.",
    "Sơ đồ phân tách chiến dịch PMax theo nhóm SKU (Hero / Margin / Catch-all).",
    "Bộ Asset Group đầy đủ (Text, Ảnh đa tỷ lệ, Video, Audience Signals, Search Themes).",
    "Checklist kiểm soát GMC (Shipping/Return policy, Brand Exclusion, Conversion Value tracking)."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
