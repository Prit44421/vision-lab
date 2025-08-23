import fastapi
import os
#importing process for process_image function
import backend.process as image_processor

app = fastapi.FastAPI()
sample_images_dir = os.path.join(os.getcwd(), "images\sample")
# print("Sample images directory:", sample_images_dir)

@app.post("/api/image_samples")
def get_image_samples(size: int=5):  #size is the number of sample images to return
    try:
        images= os.listdir(sample_images_dir)
        if len(images)< size:
            raise ValueError("Not enough sample images available")
        images = images[:size]
        return {"images": images}
    except ValueError as e:
        return {"Value error": str(e)}
    except Exception as e:
        return {"error": "An unexpected error occurred : "+str(e)}


@app.post("/api/process")
def process(image_path: str, filter: str, kernel_size: int):
    try:
        processed_path = image_processor.process_image(image_path, filter, kernel_size)
        return {"message": "Image processed successfully", "path": processed_path}
    except ValueError as e:
        return {"error": str(e)}
    except Exception as e:
        return {"error": "An unexpected error occurred : "+str(e)}    
    
@app.post("/api/upload")
def upload_image(file: fastapi.UploadFile):
    try:
        with open(f"input/{file.filename}","wb") as f:
            f.write(file.file.read())
            return {"message": "Image uploaded successfully", "path": f"input/{file.filename}"}
    except Exception as e:
        return {"error": "An unexpected error occurred : "+str(e)}
    
