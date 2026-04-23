FROM nginx:alpine
COPY index.html /usr/share/nginx/html/index.html
RUN echo 'server { listen 80; location / { root /usr/share/nginx/html; } location /api/ { proxy_pass http://workflow_service:5000; } }' > /etc/nginx/conf.d/default.conf
