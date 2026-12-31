# Heart Arrhythmia Classification

An educational machine-learning project exploring arrhythmia classification from structured input features. The repository contains a web interface and model-related files for demonstrating the workflow.

## Project overview

The project brings together:
- A web interface (`index.html`)
- A Python application (`app.py`)
- A C5.0 model file (`arrhythmia_C50.xml`)
- Dependency and deployment configuration (`requirements.txt`, `packages.txt`, and `Dockerfile`)

## Model performance

The previously reported SPSS Modeler C5.0 evaluation results are:

| Evaluation split | Accuracy |
|---|---:|
| Training | 84.72% |
| Testing | 79.46% |

![C5.0 model accuracy](assets/c50_model_accuracy.png)

These figures describe the reported evaluation run. They are not a guarantee of performance on new data.

## Workflow

![Project workflow](assets/project_workflow.png)

1. Input feature records are provided.
2. Data is prepared for the model.
3. The C5.0 model processes the input.
4. A predicted class is produced.
5. The result is displayed in the interface.

## Repository files

| File | Purpose |
|---|---|
| `index.html` | Web interface |
| `app.py` | Python application |
| `arrhythmia_C50.xml` | C5.0 model representation |
| `requirements.txt` | Python dependencies |
| `packages.txt` | Additional package configuration |
| `Dockerfile` | Container configuration |

## Run locally

1. Clone the repository.
2. Install the dependencies listed in `requirements.txt`.
3. Follow the startup command configured in `app.py` and the deployment files.

```bash
git clone https://github.com/hamedgholiee61-code/Heart_Arrhythmia.git
cd Heart_Arrhythmia
pip install -r requirements.txt
```

The exact application start command depends on the framework configured in `app.py`.

## Important note

This repository is an educational and research demonstration. Its predictions should not be used as a medical diagnosis or as a substitute for professional clinical evaluation.

## فارسی

این پروژه یک نمونه پژوهشی و آموزشی برای بررسی دسته‌بندی آریتمی قلب با استفاده از یادگیری ماشین است. فایل‌های رابط کاربری، برنامه پایتون و مدل C5.0 در مخزن قرار دارند.

نتایج ارزیابی گزارش‌شده برای مدل C5.0:
- دقت آموزش: **۸۴٫۷۲٪**
- دقت آزمون: **۷۹٫۴۶٪**

این نتایج مربوط به اجرای ارزیابی گزارش‌شده هستند و تضمین‌کننده عملکرد روی داده‌های جدید نیستند.
