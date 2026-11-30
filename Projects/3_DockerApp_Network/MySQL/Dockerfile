# Pull the official MySQL image from the Docker Hub
FROM mysql:8.0

# Set environment variables for MySQL
ENV MYSQL_ROOT_PASSWORD=demopassword
ENV MYSQL_DATABASE=demodb

# copy the initialization script into the container
COPY init.sql /docker-entrypoint-initdb.d/

# expose the default MySQL port
EXPOSE 3307

# To build the Docker image, run the following command in the terminal:
# docker build -t mysql_image MySQL/.

# to create a network,
# docker network create my_network

# to know the list of existing networks, use this command: docker network ls
# to delete the network, use this command: docker network rm my_network

# to run the MySQL container and connect it to the network, use this command:
# docker run -dp 3307:3306 --name mysql_container --network santhosh_network mysql_image

# to run the interactive MySQL client and connect it to the MySQL container, use this command:
# docker exec -it mysql_container mysql -u root -p