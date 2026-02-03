from fastapi import FastAPI, UploadFile, File
from fastapi.responses import StreamingResponse  # <--- Add this import
from rembg import remove
from PIL import Image
import io

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/remove-bg")
async def remove_bg(file: UploadFile = File(...)):
    image_bytes = await file.read()
    
    # Open the image using the Capital 'I' module
    input_image = Image.open(io.BytesIO(image_bytes))

    # Remove the background
    output_image = remove(input_image)

    # Save the result to a byte buffer
    buffer = io.BytesIO()
    output_image.save(buffer, format="PNG")
    buffer.seek(0)

    # Return as a proper image file response
    return StreamingResponse(buffer, media_type="image/png")