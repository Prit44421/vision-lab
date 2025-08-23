import argparse

#importing filters from basic.py
import backend.utils.basic as basic

def process_image(image_path: str, mode: str, kernel_size: int=0) -> str:
    if mode == "grayscale":
        processed_path = basic.grayscale_image(image_path)
    elif mode == "gaussian_blur":
        processed_path = basic.gaussian_blur(image_path, kernel_size)
    elif mode == "box_filter":
        processed_path = basic.box_filter(image_path, kernel_size)
    else:
        raise ValueError("Invalid mode")  
    return processed_path



def main():
    parser= argparse.ArgumentParser(description="Apply any filter on an image")
    parser.add_argument("image_path",type=str,help="Path of the input image")
    parser.add_argument("filter",type=str,choices=['grayscale','gaussian_blur'],help="Filter to apply")
    args=parser.parse_args()

    try:
        processed_path= process_image(args.image_path,args.filter)
        print(f"Processed image saved at: {processed_path}")
    except ValueError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
