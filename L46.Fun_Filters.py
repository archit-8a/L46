import cv2
import numpy as np

def apply_color_filter(image, filter_type):
    """Apply the specified color filter to the image."""
    # Create a copy of the image to avoid modifying the original
    filtered_image = image.copy()

    if filter_type == "original":
    # Do nothing; show the image as is
        return filtered_image

    elif filter_type == "red_tint":
    # Remove blue and green channels for red tint
        filtered_image[:, :, 1] = 0 # Green channel
        filtered_image [:, :, 0] = 0 # Blue channel

    elif filter_type == "blue_tint":
    # Remove red and green channels for blue tint
        filtered_image[:, :, 1] = 0 # Green channel
        filtered_image [:, :, 2] = 0 # Red channel

    elif filter_type == "green_tint":
    # Remove blue and red channels for green tint
        filtered_image[:, :, 0] = 0 # Blue channel
        filtered_image[:, :, 2] = 0 # Red channel

    elif filter_type == "increase_red":
    # Increase the intensity of the red channel
        filtered_image[:,:,2]=cv2.add(filtered_image[:,:,2],50) #Increase red channel

    elif filter_type == "decrease_blue":
    # Increase the intensity of the red channel
        filtered_image[:,:,0]=cv2.add(filtered_image[:,:,0],50) #Increase blue channel]

    return filtered_image

# Load the image
image_path="AiStudioCode/Computer Vision/Vegito.jpg"
image=cv2.imread(image_path)

if image is None:
    print("Error: Image not found")
else:
    #Resized the image to 800 X 800(w=800.h=800)
    image=cv2.resize(image,(1200,800))

    filter_type="original"  #Default filter type

    print("Press the following keys to apply filters:")
    print("o - Original")
    print("r - Red Tint")
    print("b - Blue_Tint")
    print("g - Green_Tint")
    print("i - Increase Red Intensity")
    print("d - Decrease Blue Intensity")
    print("q - Quit")


    while True:
        #Apply the selected filter
        filtered_image=apply_color_filter(image,filter_type)

        #Display the filtered image
        cv2.imshow("Flitered Image",filtered_image)

        #Wait for jey  press (use waitkey(0) or waitkey(1)
        key= cv2.waitKey(0) & 0xFF # 0xFF is to track the key which is pressed

        #Map key presses to filters
        if key== ord("o"):
            filter_type= "Original"
        elif key== ord("r"):
            filter_type= "Red_Tint"
        elif key== ord("b"):
            filter_type= "Blue_Tint"
        elif key== ord("g"):
            filter_type= "Green_Tint"
        elif key== ord("i"):
            filter_type= "Increase_Red"
        elif key== ord("d"):
            filter_type= "Decrease_Blue"
        elif key== ord("q"):
            print("Exiting...")
            break
        else:
            print("Invalid Key! Please Use 'o",'r','b','g','i','d','q')

    cv2.destroyAllWindows
            
