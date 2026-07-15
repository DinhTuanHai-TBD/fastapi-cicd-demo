# FastAPI CI/CD Demo

Project hoàn thành Lab 1–5 của tài liệu DevOps & CI/CD: FastAPI, pytest, Docker và GitHub Actions.

## Chức năng API

| Endpoint | Mục đích |
| --- | --- |
| `GET /` | Lời chào từ ứng dụng |
| `GET /health` | Health check trả về `{"status":"ok"}` |
| `GET /add?a=2&b=3` | Cộng hai số |
| `GET /divide?a=10&b=4` | Chia hai số; chia cho 0 trả về HTTP 400 |

## Cấu trúc

```text
.
├── app/main.py                  # FastAPI app (Lab 1)
├── tests/test_main.py            # 6 pytest tests (Lab 2)
├── Dockerfile                    # Docker image (Lab 3)
├── .dockerignore
├── requirements.txt
└── .github/workflows/ci.yml      # CI + build/push GHCR (Lab 4-5)
```

## Chạy local

Yêu cầu: Docker Desktop đang chạy.

```powershell
docker build -t fastapi-demo:v1 .
docker run -d --name demo -p 8000:8000 fastapi-demo:v1
curl http://localhost:8000/health
```

Kết quả mong đợi: `{"status":"ok"}`. Mở `http://localhost:8000/docs` để dùng Swagger UI.

Sau khi kiểm tra xong:

```powershell
docker stop demo
docker rm demo
```

## Chạy test

Không cần cài Python local; dùng image Docker đã build:

```powershell
docker run --rm -v "${PWD}:/code" --entrypoint pytest fastapi-demo:v1 -v
```

Kết quả mong đợi: `6 passed`.

## Kích hoạt Lab 4 và 5 trên GitHub

1. Tạo một repository GitHub trống, ví dụ `fastapi-cicd-demo`.
2. Trong thư mục project, thay URL dưới đây bằng repository của bạn rồi chạy:

```powershell
git init
git add .
git commit -m "Lab 1-5: FastAPI Docker CI/CD"
git branch -M main
git remote add origin https://github.com/<username>/fastapi-cicd-demo.git
git push -u origin main
```

3. Vào tab **Actions**: job `Run automated tests` phải xanh.
4. Sau khi test pass trên nhánh `main`, job `Build and push Docker image` tự đẩy image lên GitHub Container Registry (GHCR).
5. Vào mục **Packages** của repository để xem image. Image có hai tag: `latest` và `sha-<commit>`.

Chạy image đã publish (thay `<username>`):

```powershell
docker pull ghcr.io/<username>/fastapi-cicd-demo:latest
docker run -d --name demo-ghcr -p 8000:8000 ghcr.io/<username>/fastapi-cicd-demo:latest
```

Nếu package/repository là private, cần đăng nhập GHCR trước khi pull: `docker login ghcr.io`.
