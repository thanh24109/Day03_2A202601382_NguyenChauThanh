"""
🛠️ TOOL REGISTRY & SCHEMAS (Dành cho Role 2: Tool & Spec Engineer)
Nơi khai báo tất cả các "món đồ nghề" mà ReAct Agent có thể gọi.

Chủ đề: Chatbot Định Hướng Sự Nghiệp
Tools:
    - get_salary_range(job_title, location): Tra cứu mức lương thị trường
    - get_required_skills(job_title): Tra cứu kỹ năng cần thiết
    - get_career_roadmap(job_title): Tra cứu lộ trình phát triển nghề nghiệp
"""


# ---------------------------------------------------------------------------
# 📦 DỮ LIỆU GIẢ LẬP (Mock Data) — thay thế bằng API thực khi cần
# ---------------------------------------------------------------------------

_SALARY_DATA = {
    "software engineer": {
        "hà nội": "15,000,000 – 35,000,000 VNĐ/tháng",
        "tp.hcm": "18,000,000 – 40,000,000 VNĐ/tháng",
        "đà nẵng": "12,000,000 – 28,000,000 VNĐ/tháng",
        "việt nam": "12,000,000 – 40,000,000 VNĐ/tháng",
    },
    "data analyst": {
        "hà nội": "12,000,000 – 28,000,000 VNĐ/tháng",
        "tp.hcm": "14,000,000 – 32,000,000 VNĐ/tháng",
        "đà nẵng": "10,000,000 – 22,000,000 VNĐ/tháng",
        "việt nam": "10,000,000 – 32,000,000 VNĐ/tháng",
    },
    "data scientist": {
        "hà nội": "20,000,000 – 50,000,000 VNĐ/tháng",
        "tp.hcm": "22,000,000 – 55,000,000 VNĐ/tháng",
        "đà nẵng": "15,000,000 – 40,000,000 VNĐ/tháng",
        "việt nam": "15,000,000 – 55,000,000 VNĐ/tháng",
    },
    "ai engineer": {
        "hà nội": "25,000,000 – 60,000,000 VNĐ/tháng",
        "tp.hcm": "28,000,000 – 70,000,000 VNĐ/tháng",
        "đà nẵng": "18,000,000 – 45,000,000 VNĐ/tháng",
        "việt nam": "18,000,000 – 70,000,000 VNĐ/tháng",
    },
    "product manager": {
        "hà nội": "20,000,000 – 55,000,000 VNĐ/tháng",
        "tp.hcm": "25,000,000 – 65,000,000 VNĐ/tháng",
        "đà nẵng": "15,000,000 – 40,000,000 VNĐ/tháng",
        "việt nam": "15,000,000 – 65,000,000 VNĐ/tháng",
    },
    "frontend developer": {
        "hà nội": "12,000,000 – 30,000,000 VNĐ/tháng",
        "tp.hcm": "15,000,000 – 35,000,000 VNĐ/tháng",
        "đà nẵng": "10,000,000 – 25,000,000 VNĐ/tháng",
        "việt nam": "10,000,000 – 35,000,000 VNĐ/tháng",
    },
    "backend developer": {
        "hà nội": "15,000,000 – 35,000,000 VNĐ/tháng",
        "tp.hcm": "18,000,000 – 40,000,000 VNĐ/tháng",
        "đà nẵng": "12,000,000 – 28,000,000 VNĐ/tháng",
        "việt nam": "12,000,000 – 40,000,000 VNĐ/tháng",
    },
}

_SKILLS_DATA = {
    "software engineer": [
        "Lập trình hướng đối tượng (OOP) với Python/Java/C++",
        "Cấu trúc dữ liệu & Giải thuật (DSA)",
        "Git & Version Control (GitHub/GitLab)",
        "Hiểu biết cơ bản về Cơ sở dữ liệu SQL & NoSQL",
        "Unit Testing & TDD (Test-Driven Development)",
        "Làm việc nhóm Agile/Scrum",
        "Kỹ năng đọc hiểu tài liệu kỹ thuật tiếng Anh",
    ],
    "data analyst": [
        "SQL nâng cao (JOIN, Subquery, Window Function)",
        "Python hoặc R cho phân tích dữ liệu (Pandas, NumPy)",
        "Trực quan hóa dữ liệu (Power BI, Tableau, Matplotlib)",
        "Thống kê mô tả & suy luận thống kê",
        "Excel nâng cao (Pivot Table, VLOOKUP)",
        "Kỹ năng kể chuyện bằng dữ liệu (Data Storytelling)",
        "Hiểu business domain của ngành đang làm",
    ],
    "data scientist": [
        "Machine Learning cơ bản đến nâng cao (Scikit-learn)",
        "Deep Learning (TensorFlow / PyTorch)",
        "Python nâng cao (Pandas, NumPy, SciPy)",
        "Thống kê & Xác suất (Bayesian, Hypothesis Testing)",
        "Feature Engineering & Model Evaluation",
        "SQL và xử lý Big Data (Spark cơ bản)",
        "Kỹ năng trình bày kết quả nghiên cứu",
    ],
    "ai engineer": [
        "Deep Learning & Neural Networks (CNN, RNN, Transformer)",
        "LLM & Prompt Engineering (GPT, Gemini, Claude)",
        "MLOps: CI/CD cho model, Docker, Kubernetes",
        "Python chuyên sâu + Framework AI (LangChain, LlamaIndex)",
        "Vector Database (Pinecone, Chroma, Weaviate)",
        "API Design & RESTful Services",
        "Cloud AI Services (AWS SageMaker, GCP Vertex AI, Azure ML)",
    ],
    "product manager": [
        "Tư duy sản phẩm & User-Centric Design",
        "Phân tích yêu cầu & viết PRD (Product Requirement Document)",
        "Agile/Scrum: Sprint Planning, Backlog Grooming",
        "Kỹ năng giao tiếp và thuyết phục stakeholders",
        "Phân tích dữ liệu cơ bản (Google Analytics, Mixpanel)",
        "Wireframing & Prototyping (Figma cơ bản)",
        "Hiểu kỹ thuật đủ để giao tiếp với Engineering team",
    ],
    "frontend developer": [
        "HTML5, CSS3 (Flexbox, Grid, Responsive Design)",
        "JavaScript/TypeScript nâng cao (ES6+, Async/Await)",
        "React hoặc Vue.js (Component, State Management)",
        "RESTful API consumption & Axios/Fetch",
        "Git & GitHub (branching, PR workflow)",
        "Hiệu năng frontend (Lazy loading, Code splitting)",
        "Testing (Jest, React Testing Library)",
    ],
    "backend developer": [
        "Python (FastAPI/Django) hoặc Node.js (Express) hoặc Java (Spring Boot)",
        "Thiết kế RESTful API & GraphQL",
        "Cơ sở dữ liệu SQL (PostgreSQL/MySQL) & NoSQL (MongoDB/Redis)",
        "Authentication & Authorization (JWT, OAuth2)",
        "Docker & Container cơ bản",
        "Viết Unit Test & Integration Test",
        "Hiểu cơ bản về Cloud (AWS/GCP/Azure)",
    ],
}

_ROADMAP_DATA = {
    "software engineer": (
        "📍 Lộ trình trở thành Software Engineer:\n"
        "  Tháng 1–3   : Học Python/Java cơ bản, DSA, Git\n"
        "  Tháng 4–6   : Học OOP, Design Pattern, Unit Testing\n"
        "  Tháng 7–9   : Xây dựng 2–3 project cá nhân, học cơ bản về SQL\n"
        "  Tháng 10–12 : Thực tập hoặc tham gia open-source project\n"
        "  Năm 2        : Đi làm Junior SE, học thêm System Design\n"
        "  Năm 3–5     : Lên Senior SE, chuyên sâu 1 domain (Backend/Frontend/DevOps)"
    ),
    "data analyst": (
        "📍 Lộ trình trở thành Data Analyst:\n"
        "  Tháng 1–2   : Học SQL cơ bản đến nâng cao\n"
        "  Tháng 3–4   : Học Python (Pandas, NumPy) & Thống kê\n"
        "  Tháng 5–6   : Học Power BI hoặc Tableau\n"
        "  Tháng 7–9   : Thực hành với dataset thực tế (Kaggle)\n"
        "  Tháng 10–12 : Xây portfolio 2–3 case study phân tích\n"
        "  Năm 2        : Đi làm Junior DA, học thêm A/B Testing & Business sense"
    ),
    "data scientist": (
        "📍 Lộ trình trở thành Data Scientist:\n"
        "  Tháng 1–3   : Vững Python, SQL, Thống kê & Xác suất\n"
        "  Tháng 4–6   : Học Machine Learning (Scikit-learn, Kaggle)\n"
        "  Tháng 7–9   : Học Deep Learning (TensorFlow/PyTorch)\n"
        "  Tháng 10–12 : Hoàn thành 1 project ML end-to-end (từ data đến deploy)\n"
        "  Năm 2        : Đi làm Junior DS, tham gia Kaggle competition\n"
        "  Năm 3–5     : Chuyên sâu NLP/CV/Tabular, publish paper hoặc blog"
    ),
    "ai engineer": (
        "📍 Lộ trình trở thành AI Engineer:\n"
        "  Tháng 1–3   : Vững Python, Machine Learning & Deep Learning cơ bản\n"
        "  Tháng 4–6   : Học LLM (Prompt Engineering, RAG, Fine-tuning)\n"
        "  Tháng 7–9   : Học MLOps (Docker, CI/CD, model serving)\n"
        "  Tháng 10–12 : Xây AI Agent project thực tế (LangChain/LlamaIndex)\n"
        "  Năm 2        : Đi làm Junior AI Engineer, học Cloud AI Services\n"
        "  Năm 3–5     : Thiết kế hệ thống AI quy mô lớn, lead AI project"
    ),
    "product manager": (
        "📍 Lộ trình trở thành Product Manager:\n"
        "  Tháng 1–3   : Đọc sách PM (Inspired, Lean Startup), học Agile/Scrum\n"
        "  Tháng 4–6   : Học Figma cơ bản, viết PRD & User Story\n"
        "  Tháng 7–9   : Thực hành phân tích case study sản phẩm nổi tiếng\n"
        "  Tháng 10–12 : Tham gia hackathon hoặc thực tập PM\n"
        "  Năm 2        : Đi làm Associate PM, học thêm data-driven decision\n"
        "  Năm 3–5     : Lên PM, quản lý roadmap sản phẩm độc lập"
    ),
    "frontend developer": (
        "📍 Lộ trình trở thành Frontend Developer:\n"
        "  Tháng 1–2   : HTML5, CSS3 (Flexbox, Grid)\n"
        "  Tháng 3–4   : JavaScript ES6+ (DOM, Async/Await, Fetch)\n"
        "  Tháng 5–6   : Học React.js (Component, Hook, State)\n"
        "  Tháng 7–9   : Xây 2–3 project web hoàn chỉnh, deploy lên Vercel\n"
        "  Tháng 10–12 : Học TypeScript & Testing (Jest)\n"
        "  Năm 2        : Đi làm Junior FE, học thêm Performance & Accessibility"
    ),
    "backend developer": (
        "📍 Lộ trình trở thành Backend Developer:\n"
        "  Tháng 1–2   : Học Python (FastAPI) hoặc Node.js (Express)\n"
        "  Tháng 3–4   : Thiết kế RESTful API & học SQL (PostgreSQL)\n"
        "  Tháng 5–6   : Học Authentication (JWT), Docker cơ bản\n"
        "  Tháng 7–9   : Xây project backend hoàn chỉnh (CRUD + Auth)\n"
        "  Tháng 10–12 : Học thêm Redis, Message Queue cơ bản\n"
        "  Năm 2        : Đi làm Junior BE, học thêm System Design"
    ),
}

# Danh sách các nghề được hỗ trợ (dùng để validate)
_SUPPORTED_JOBS = list(_SKILLS_DATA.keys())


# ---------------------------------------------------------------------------
# 🛠️ TOOL FUNCTIONS
# ---------------------------------------------------------------------------

def get_salary_range(job_title: str, location: str = "Việt Nam") -> str:
    """
    Tra cứu mức lương thị trường cho một chức danh tại một địa điểm.

    Args:
        job_title (str): Chức danh công việc cần tra cứu.
                         Ví dụ: 'Data Analyst', 'AI Engineer', 'Software Engineer'
        location (str): Địa điểm làm việc. Mặc định là 'Việt Nam'.
                         Hỗ trợ: 'Hà Nội', 'TP.HCM', 'Đà Nẵng', 'Việt Nam'

    Returns:
        str: Thông tin mức lương dạng chuỗi văn bản.
             Ví dụ: "Mức lương Data Analyst tại TP.HCM: 14,000,000 – 32,000,000 VNĐ/tháng"
             Nếu không tìm thấy: Trả về chuỗi thông báo lỗi (không crash).

    Error Semantics:
        - Nếu job_title không có trong danh sách hỗ trợ → trả về thông báo lỗi kèm gợi ý.
        - Nếu location không hỗ trợ → fallback về mức lương toàn quốc.
        - Không bao giờ raise Exception hay crash chương trình.

    Examples:
        >>> get_salary_range("Data Analyst", "TP.HCM")
        "Mức lương Data Analyst tại TP.HCM: 14,000,000 – 32,000,000 VNĐ/tháng ..."
        >>> get_salary_range("Pháp Sư Rồng Bay", "Sao Hoả")
        "LỖI: Không tìm thấy dữ liệu lương cho chức danh 'Pháp Sư Rồng Bay' ..."
    """
    try:
        job_key = job_title.strip().lower()
        loc_key = location.strip().lower()

        # Chuẩn hóa tên địa điểm phổ biến
        loc_aliases = {
            "hcm": "tp.hcm",
            "ho chi minh": "tp.hcm",
            "sài gòn": "tp.hcm",
            "saigon": "tp.hcm",
            "hanoi": "hà nội",
            "da nang": "đà nẵng",
            "viet nam": "việt nam",
            "vietnam": "việt nam",
        }
        loc_key = loc_aliases.get(loc_key, loc_key)

        # Kiểm tra job_title có hỗ trợ không
        if job_key not in _SALARY_DATA:
            supported = ", ".join(j.title() for j in _SUPPORTED_JOBS)
            return (
                f"LỖI: Không tìm thấy dữ liệu lương cho chức danh '{job_title}'. "
                f"Các nghề hiện đang được hỗ trợ: {supported}."
            )

        job_salaries = _SALARY_DATA[job_key]

        # Kiểm tra location có hỗ trợ không, fallback về Việt Nam
        if loc_key not in job_salaries:
            salary = job_salaries.get("việt nam", "Chưa có dữ liệu")
            return (
                f"Mức lương {job_title.title()} tại '{location}' chưa có trong cơ sở dữ liệu. "
                f"Mức lương trung bình toàn quốc: {salary}. "
                f"(Nguồn: Khảo sát thị trường IT Việt Nam 2025)"
            )

        salary = job_salaries[loc_key]
        return (
            f"Mức lương {job_title.title()} tại {location.title()}: {salary}. "
            f"(Nguồn: Khảo sát thị trường IT Việt Nam 2025 — "
            f"Mức lương thực tế phụ thuộc kinh nghiệm, kỹ năng và công ty.)"
        )

    except Exception as e:
        return f"LỖI hệ thống khi tra cứu lương cho '{job_title}' tại '{location}': {str(e)}"


def get_required_skills(job_title: str) -> str:
    """
    Tra cứu danh sách các kỹ năng cần thiết để làm việc trong một lĩnh vực nghề nghiệp.

    Args:
        job_title (str): Chức danh công việc cần tra cứu kỹ năng.
                         Ví dụ: 'AI Engineer', 'Data Scientist', 'Frontend Developer'

    Returns:
        str: Danh sách kỹ năng dạng chuỗi văn bản, được đánh số thứ tự.
             Nếu không tìm thấy: Trả về chuỗi thông báo lỗi (không crash).

    Error Semantics:
        - Nếu job_title không có trong danh sách hỗ trợ → trả về thông báo lỗi kèm gợi ý.
        - Không bao giờ raise Exception hay crash chương trình.

    Examples:
        >>> get_required_skills("AI Engineer")
        "Kỹ năng cần thiết cho AI Engineer: 1. Deep Learning & Neural Networks ..."
        >>> get_required_skills("Thám Tử Mèo")
        "LỖI: Không tìm thấy thông tin kỹ năng cho chức danh 'Thám Tử Mèo' ..."
    """
    try:
        job_key = job_title.strip().lower()

        if job_key not in _SKILLS_DATA:
            supported = ", ".join(j.title() for j in _SUPPORTED_JOBS)
            return (
                f"LỖI: Không tìm thấy thông tin kỹ năng cho chức danh '{job_title}'. "
                f"Các nghề hiện đang được hỗ trợ: {supported}."
            )

        skills = _SKILLS_DATA[job_key]
        skills_list = "\n".join(f"  {i + 1}. {s}" for i, s in enumerate(skills))

        return (
            f"Kỹ năng cần thiết cho {job_title.title()} (top {len(skills)} kỹ năng):\n"
            f"{skills_list}\n"
            f"(Nguồn: Tổng hợp từ JD thực tế trên TopCV, LinkedIn Việt Nam 2025)"
        )

    except Exception as e:
        return f"LỖI hệ thống khi tra cứu kỹ năng cho '{job_title}': {str(e)}"


def get_career_roadmap(job_title: str) -> str:
    """
    Tra cứu lộ trình học tập và phát triển để đạt được một chức danh nghề nghiệp.

    Args:
        job_title (str): Chức danh công việc cần tra cứu lộ trình.
                         Ví dụ: 'AI Engineer', 'Data Analyst', 'Product Manager'

    Returns:
        str: Lộ trình phát triển theo timeline tháng/năm, dạng chuỗi văn bản.
             Nếu không tìm thấy: Trả về chuỗi thông báo lỗi (không crash).

    Error Semantics:
        - Nếu job_title không có trong danh sách hỗ trợ → trả về thông báo lỗi kèm gợi ý.
        - Không bao giờ raise Exception hay crash chương trình.

    Examples:
        >>> get_career_roadmap("Data Scientist")
        "📍 Lộ trình trở thành Data Scientist: Tháng 1–3: Vững Python, SQL ..."
        >>> get_career_roadmap("Ninja Vũ Trụ")
        "LỖI: Không tìm thấy lộ trình cho chức danh 'Ninja Vũ Trụ' ..."
    """
    try:
        job_key = job_title.strip().lower()

        if job_key not in _ROADMAP_DATA:
            supported = ", ".join(j.title() for j in _SUPPORTED_JOBS)
            return (
                f"LỖI: Không tìm thấy lộ trình cho chức danh '{job_title}'. "
                f"Các nghề hiện đang được hỗ trợ: {supported}."
            )

        roadmap = _ROADMAP_DATA[job_key]
        return (
            f"{roadmap}\n"
            f"(Nguồn: Tổng hợp từ mentor IT Việt Nam & Career path thực tế 2025 — "
            f"Thời gian thực tế phụ thuộc vào nỗ lực và nền tảng của từng người.)"
        )

    except Exception as e:
        return f"LỖI hệ thống khi tra cứu lộ trình cho '{job_title}': {str(e)}"


# ---------------------------------------------------------------------------
# 📋 TOOL REGISTRY — đăng ký để Agent sử dụng
# ---------------------------------------------------------------------------

AVAILABLE_TOOLS = {
    "get_salary_range": get_salary_range,
    "get_required_skills": get_required_skills,
    "get_career_roadmap": get_career_roadmap,
}
