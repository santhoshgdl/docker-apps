# Pull Base Image for Python 3.8
FROM python:3.8-slim

# We setup a working directory in the image itself, so that we can copy our application code into it.
# Set the working directory in the Image. App will be created in the image, originally it is created in the image but container will be replicated from the image, so we need to set the working directory in the image itself.
WORKDIR /app

# This app folder is registered for my image, so whatever I copy into this folder will be available in the container.


# copy the current directory contents into the container at /app -> . is the current directory, /app is the working directory in the image.
# For example COPY app.py /app will copy the app.py file from the current directory to the /app directory in the image like source and destination. But we want to copy all the files in the current directory to the /app directory in the image, so we use COPY . /app
COPY . /app

# Run the application, Only run when the container is started, not when the image is built. So we use CMD instead of RUN. 
CMD ["python", "app.py"]

# To create the image, we will run the following command in the terminal:
# docker build -t first_app_image . 

# To create the latest image, we will run the following command in the terminal:
# docker build -t first_app_image:latest .

#To create an image, we will run the following command in the terminal:
# docker build -t first_app_image:0.1 .

# when you say build, you are creating an image, when you say run, you are creating a container from the image. So we will run the following command in the terminal to create a container from the image:
# docker run -it first_app_image:latest
# docker build --name first_python_container first_python_app

# we built the container and python code is executed and it's executed from docker container, so we can see the output of the python code in the terminal. So we can say that our docker container is working fine and our python code is executed successfully in the docker container.

# restart your python container by this command: docker start -ai first_python_container
# to know the containers, use this command: docker ps -a
# to stop the container, use this command: docker stop first_python_container or docker stop <container_id>
# To remove the container, use this command: docker rm first_python_container or docker rm <container_id>
# to know the images, use this command: docker images or docker image ls
# to remove the images, use this command: docker rmi first_app_image or docker rmi <image_id>