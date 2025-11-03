from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(
    title="PLMPNZ Web Service Template",
    description="A template for web services compliant with the PLMPNZ license."
)

# The core requirement of the PLMPNZ license for digital platforms (point 6)
# is to ensure users can see the source code. This endpoint fulfills that.
SOURCE_CODE_URL = "https://github.com/michamichev123-hub/PLMPNZ-Web-Service-Template"

@app.get("/")
async def root():
    """
    A simple root endpoint.
    """
    return {"message": "Welcome to the PLMPNZ Compliant Web Service!",
            "status": "Running"}

@app.get("/source")
async def get_source_code():
    """
    Provides the link to the source code, fulfilling the PLMPNZ license requirement.
    """
    return JSONResponse(content={
        "message": "As required by the PLMPNZ license, the source code for this service is openly available.",
        "source_url": SOURCE_CODE_URL
    })

@app.get("/health")
async def health_check():
    """
    Health check endpoint.
    """
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    # Note: In a real deployment, you would use a proper ASGI server like Gunicorn
    # and not run uvicorn directly like this.
    uvicorn.run(app, host="0.0.0.0", port=8000)
