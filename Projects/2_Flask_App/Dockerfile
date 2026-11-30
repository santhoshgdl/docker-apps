# pull base image for python 3.8
FROM python:3.8-slim

# set working directory in the image
WORKDIR /app

# copy the requirements.txt file into the image
#COPY requirements.txt /app/requirements.txt

# Install the dependencies from the requirements.txt file
# RUN pip install --no-cache-dir -r requirements.txt

# # copy the current directory contents into the container at /app
# COPY . /app

#  copy everything needed from the current director 
COPY . .

RUN pip install --no-cache-dir -r requirements.txt

# run the application, only run when the container is started, not when the image is built. so we use CMD instead of RUN.
CMD ["python", "app.py"]

# to create the image, we will run the following command in the terminal: cd Projects/2_Flask_App
# docker build -t flask_app_image .
# after creating the image, we will run the following command in the terminal to create a container from the image:
# docker run --name flask_container flask_image
#  docker run -p 5000:5000  --name flask_container flask_image for port-mapping, so that we can access the flask app from the browser.
# 5000 is the default port for flask app, so we are mapping the port 5000 of the container to the port 5000 of the host machine. so that we can access the flask app from the browser using http://localhost:5000