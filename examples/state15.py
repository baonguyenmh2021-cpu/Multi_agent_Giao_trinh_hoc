class State(TypedDict):
    jd_text: str            # đầu vào
    jd: dict                # kết quả parse_jd
    cv_text: str            # CV gốc
    cv_tailored: str        # kết quả tailor_cv
    letter: str             # kết quả write_letter
    feedback: str           # góp ý của critic
    approved: bool
    round: int
