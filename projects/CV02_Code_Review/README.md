# CV02 — Code Review / Dev Team
    **Dự kiến sau P08:** Lead TV1, builder TV3, reviewer TV2; nhóm xác nhận lại.
    - MVP: Diff fixture; reviewer và approve thủ công; không auto-run mã PR.
    - Stack: CrewAI, GitHub read-only.
    - Metrics cần đo: Precision review, test pass rate, false positives. Chưa có số.
    - Phase dự án: spec & benchmark → source → test / negative cases → eval thực tế → deploy khi an toàn → README/demo.
    - Gate: bộ test dữ liệu có quyền, baseline cố định, kiểm thử thất bại, metric có log, review độc lập.
    - Dùng templates/PROJECT_SPEC.md; không coi đây là ứng dụng hoàn chỉnh.
