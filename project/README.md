# ABC Technologies Corporate Website — DevOps Project

Static corporate website (Home, About Us, Services, Careers, Contact Us, Gallery)
deployed using a complete DevOps pipeline: Git → Jenkins → Docker → Kubernetes,
with monitoring via Nagios, Graphite, and Grafana.

See the full step-by-step guide document: `DevOps_Assignment_Complete_Guide.docx`
(provided separately) for exact Windows instructions from zero.

## Folder structure
```
├── index.html, about.html, services.html, careers.html, contact.html, gallery.html
├── css/style.css
├── js/script.js
├── Dockerfile
├── Jenkinsfile
├── k8s/
│   ├── deployment.yaml
│   └── service.yaml
└── monitoring/
    ├── docker-compose.yml      # Graphite + Grafana + Nagios
    ├── nagios/objects/website.cfg
    └── send_metrics.py         # pushes real CPU/Mem/Network into Graphite
```

## Quick commands (after installing Docker Desktop & enabling Kubernetes)
```
docker build -t abc-technologies-website .
docker run -d -p 8090:80 --name abc-website abc-technologies-website
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
cd monitoring
docker compose up -d
python send_metrics.py
```
