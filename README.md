# MediNotes Pro

An AI-powered consultation assistant for healthcare professionals. Doctors enter patient visit notes, and the app uses the OpenAI API to generate a visit summary, next steps, and a patient-friendly email draft — streamed in real time.

Built as a full-stack web app, containerized with Docker, and deployed serverlessly on AWS Lambda.

## What it does

1. **Capture consultation notes** — patient name, visit date, and free-text clinical notes
2. **Generate AI output** — OpenAI produces three sections:
   - Summary for the doctor's records
   - Next steps for the doctor
   - Draft email to the patient in plain language
3. **Stream results live** — responses appear incrementally via Server-Sent Events (SSE)

Authentication and subscription access are handled by [Clerk](https://clerk.com).

## Architecture highlight

The app is packaged as a **single Docker image** and deployed to **AWS Lambda** (container image package type):

```
GitHub (main) → GitHub Actions → Docker build → Amazon ECR → AWS Lambda
```

**Multi-stage Docker build:**
- **Stage 1** — Build the Next.js frontend as a static export
- **Stage 2** — Python 3.12 + FastAPI serves the API and static files, with the [AWS Lambda Web Adapter](https://github.com/awslabs/aws-lambda-web-adapter) for Lambda compatibility

This keeps frontend and backend in one deployable unit while staying serverless on AWS.

## Tech stack

| Layer | Technology |
|-------|------------|
| Frontend | Next.js, React, Tailwind CSS |
| Backend | FastAPI, Uvicorn |
| AI | OpenAI API (streaming chat completions) |
| Auth | Clerk |
| Container | Docker (multi-stage) |
| Cloud | AWS ECR, AWS Lambda |
| CI/CD | GitHub Actions |

## CI/CD pipeline

On every push to the `main` branch, [`.github/workflows/aws.yml`](.github/workflows/aws.yml) automatically:

1. Checks out the code
2. Authenticates with AWS
3. Builds the Docker image (linux/amd64)
4. Pushes the image to Amazon ECR (tagged with commit SHA and `latest`)
5. Updates the Lambda function to use the new image
6. Waits for the deployment to complete

No manual deploy steps are required after the initial AWS setup (ECR repository, Lambda function, and GitHub secrets).

## Project structure

```
medi_note/
├── pages/              # Next.js frontend (landing + consultation form)
├── api/server.py       # FastAPI backend + OpenAI integration
├── Dockerfile          # Multi-stage build (Next.js + Python)
├── requirements.txt    # Python dependencies
└── .github/workflows/  # AWS deploy pipeline
```


