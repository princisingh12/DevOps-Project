# Use a lightweight web server image to host the static website
FROM nginx:alpine

# Remove default nginx welcome page
RUN rm -rf /usr/share/nginx/html/*

# Copy website files into nginx's web root
COPY . /usr/share/nginx/html

# nginx listens on port 80 by default
EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
