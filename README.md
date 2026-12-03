# Hybrid AI Real-Time Computer Vision Bot (`vision-live`)

A cross-platform mobile and desktop web application that combines **instantaneous on-device object tracking** (TensorFlow.js COCO-SSD) with **on-demand deep visual analysis** powered by Google's Gemini API and a Python FastAPI serverless backend on Vercel.

---

## Key Features

- **Instant Local Object Tracking (Edge AI):** Runs TensorFlow.js (`coco-ssd`) directly in the browser for lag-free bounding boxes at live camera frame rates.
- **On-Demand Cloud Deep Scan:** Captures, downscales (`512px` width), and compresses frames into lightweight JPEGs before querying the Gemini Vision API for rich, detailed object descriptions.
- **Automatic Model Fallback Chain:** Automatically cycles through backup Gemini models (`gemini-3.6-flash`, `gemini-3.5-flash-lite`, `gemini-3.8-flash`, `gemini-3.1-flash-lite`) if an endpoint returns HTTP `503` (overload) or `429` (rate limit).
- **Mobile-Ready Controls:** Supports front/rear camera switching (`Flip Cam`), clean overlay canvas alignment, and direct error reporting in the UI.

---

## Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript, Canvas API, WebRTC (`getUserMedia`) |
| **Local AI** | TensorFlow.js (`@tensorflow/tfjs`) + COCO-SSD (`@tensorflow-models/coco-ssd`) |
| **Backend** | Python 3.12, FastAPI, Pillow (`PIL`) |
| **Cloud AI** | Google Gemini API (`google-genai` SDK) |
| **Deployment** | Vercel Serverless Functions |

---

## Project Structure

```text
vision-live/
├── api/
│   └── index.py          # FastAPI backend & Gemini fallback pipeline
├── index.html            # Camera UI, TensorFlow.js tracker, and Deep Scan client
├── requirements.txt      # Python dependencies for Vercel
├── vercel.json           # API rewrite routing configuration
├── .env.example          # Environment variable template
├── .gitignore            # Keeps .vercel, API keys, and cache files out of Git
├── LICENSE               # MIT License
└── README.md             # Project documentation
```

---

## Quick Start & Deployment

### 1. Prerequisites
- [Python 3.10+](https://www.python.org/)
- [Node.js & npm](https://nodejs.org/) (for Vercel CLI)
- A Gemini API key from [Google AI Studio](https://aistudio.google.com/)

### 2. Local Development (Optional)
```bash
git clone https://github.com/<your-username>/vision-live.git
cd vision-live
pip install -r requirements.txt uvicorn
cp .env.example .env
# Add your GEMINI_API_KEY inside .env
uvicorn api.index:app --reload
```

### 3. Deploy to Vercel
1. Link or import this repository in your [Vercel Dashboard](https://vercel.com/), or deploy via CLI:
   ```bash
   npx vercel --prod
   ```
2. In Vercel **Project Settings → Environment Variables**, add:
   - **Key:** `GEMINI_API_KEY`
   - **Value:** *Your Google AI Studio API key*
3. Redeploy to apply the environment variable:
   ```bash
   npx vercel --prod --force
   ```

---

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
