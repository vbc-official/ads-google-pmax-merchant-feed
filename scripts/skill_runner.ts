import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
