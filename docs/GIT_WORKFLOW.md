# Git/GitHub
- main là baseline đã review; không push thẳng. Patch v4 dùng upgrade/v4-team.
- Từ main sạch: git switch main; git pull --ff-only; git switch -c learn/tv1/p01-b01.
- Làm practice/TV1/P01/B01; git status --short; git add -- practice/TV1/P01/B01; git diff --cached; git commit -m "TV1 P01 B01: practice"; git push -u origin HEAD.
- GitHub → Compare & pull request, base main; chọn reviewer theo TEAM_WORKFLOW. Tránh auto-merge đến khi reviewer đã xem code, bằng chứng và CI.
- Nếu đang có thay đổi chưa commit, commit hoặc cất riêng trước khi switch; không dùng reset --hard, clean -fd hoặc force push.
- Nếu branch đã tồn tại, git switch tên-nhánh; không tạo lại. Để nhận main mới, làm trên worktree sạch, git fetch origin; git merge origin/main; giải quyết conflict rồi review.
- Repo public: git diff --cached trước commit, tuyệt đối không push .env, API key, dữ liệu định danh. Nếu lộ token, rotate/revoke ngay.
