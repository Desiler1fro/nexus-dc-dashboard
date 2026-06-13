# Nexus Data Corp — Operations & Intelligence Center

Dashboard interno de operaciones e inteligencia de negocio para **Nexus Data Corp**, un centro de datos de colocación Tier III ubicado en Mérida, Yucatán, México. Desarrollado como proyecto académico para la materia **E-CED-2 · Data Centers** de la Universidad Politécnica de Yucatán (UPY), generación 2026.

---

## Descripción

La aplicación simula el centro de control de un data center real: agrupa en un solo lugar los cinco dominios clave de operación e inteligencia estratégica que un NOC/director técnico necesita monitorear día a día.

| Módulo | Contenido |
|--------|-----------|
| **Operaciones** | SLA de uptime (gauge + histórico 12 meses), registro de incidentes con filtros, procesos MAC (Move · Add · Change) |
| **Energía** | Tendencias de PUE, consumo por MWh, desglose de costo en MXN, calculadora interactiva de PUE con huella de CO₂ |
| **Seguridad** | Checklist TIA-942-B Tier III, estado de controles ISO 27001:2022 con radar, modelo de defensa en profundidad (4 perímetros) |
| **Inteligencia de Mercado** | Tamaño del mercado DC en México (2019–2028), hotspots regionales, modelos de despliegue, paisaje competitivo |
| **Tecnologías Emergentes** | Tech Radar interactivo, línea de tiempo de adopción 2024–2030, matriz Impacto × Preparación, recomendaciones estratégicas |

> Los datos operativos de Nexus son ficticios pero internamente consistentes. Los datos de mercado provienen de CBRE, Synergy Research Group, IDC, Gartner y Statista (reportes 2024–2025).

---

## Stack Tecnológico

| Capa | Tecnología | Versión |
|------|-----------|---------|
| Lenguaje | Python | 3.11 |
| Framework UI | Streamlit | 1.33.0 |
| Visualización | Plotly | 5.22.0 |
| Datos | Pandas | 2.2.2 |
| Datos sintéticos | Faker | 24.11.0 |
| Contenedor | Docker | python:3.11-slim |
| Registry | Amazon ECR | — |
| Orquestación | Amazon ECS Fargate | — |
| Balanceador | AWS Application Load Balancer | — |
| IaC | Terraform | ≥ 1.3.0 (provider AWS ~5.0) |
| CI/CD | GitHub Actions | — |

---

## Estructura del Proyecto

```
nexus-dc-dashboard/
│
├── app.py                      # Página de inicio — KPIs globales y navegación
│
├── pages/
│   ├── 01_operations.py        # Módulo Operaciones (SLA, incidentes, MACs)
│   ├── 02_energy.py            # Módulo Energía (PUE, consumo, calculadora)
│   ├── 03_security.py          # Módulo Seguridad (TIA-942, ISO 27001)
│   ├── 04_market.py            # Módulo Inteligencia de Mercado
│   └── 05_emerging_tech.py     # Módulo Tecnologías Emergentes
│
├── infra/
│   ├── main.tf                 # Recursos AWS: VPC, ECR, ECS, ALB
│   ├── variables.tf            # Variables configurables de infraestructura
│   └── outputs.tf              # Outputs: URL del ALB, ARNs
│
├── .github/
│   └── workflows/
│       └── deploy.yml          # Pipeline CI/CD — build → push ECR → deploy ECS
│
├── Dockerfile                  # Imagen de producción (puerto 8501)
├── requirements.txt            # Dependencias Python
└── .gitignore
```

---

## Cómo correrlo

### Opción 1 — Local (desarrollo)

**Requisitos:** Python 3.11+ y pip.

```bash
# Clonar el repositorio
git clone <url-del-repo>
cd nexus-dc-dashboard

# Crear entorno virtual e instalar dependencias
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Iniciar la aplicación
streamlit run app.py
```

La app quedará disponible en `http://localhost:8501`.

---

### Opción 2 — Docker

```bash
# Construir la imagen
docker build -t nexus-dc-dashboard .

# Ejecutar el contenedor
docker run -p 8501:8501 nexus-dc-dashboard
```

Acceder en `http://localhost:8501`.

---

### Opción 3 — AWS ECS Fargate (producción)

La infraestructura se provisiona con Terraform y el despliegue es automático vía GitHub Actions al hacer push a `main`.

#### Provisionar infraestructura (una sola vez)

```bash
cd infra
terraform init
terraform plan
terraform apply
```

Terraform crea: VPC, subnets públicas, ECR, ECS Cluster + Service (Fargate), ALB y CloudWatch Logs.

#### Variables de Terraform

| Variable | Descripción | Default |
|----------|-------------|---------|
| `aws_region` | Región de AWS | `us-east-1` |
| `app_name` | Nombre base de los recursos | `nexus-dc-dashboard` |
| `container_port` | Puerto del contenedor | `8501` |
| `task_cpu` | CPU del task ECS (unidades) | `512` (0.5 vCPU) |
| `task_memory` | Memoria del task ECS (MiB) | `1024` |

#### Secrets requeridos en GitHub

Para que el pipeline de CI/CD funcione, configura estos secrets en el repositorio:

| Secret | Descripción |
|--------|-------------|
| `AWS_ACCESS_KEY_ID` | Access key de un IAM user con permisos ECR + ECS |
| `AWS_SECRET_ACCESS_KEY` | Secret key correspondiente |

#### Outputs de Terraform

Tras el `apply`, Terraform muestra la URL pública:

```
alb_dns_name = "http://<nombre>.us-east-1.elb.amazonaws.com"
```

---

## Pipeline CI/CD

Cada push a la rama `main` desencadena automáticamente:

1. **Build** — construye la imagen Docker
2. **Push** — sube la imagen a Amazon ECR (tag `latest` + tag del commit SHA)
3. **Deploy** — fuerza un nuevo despliegue en ECS y espera a que el servicio se estabilice

---

## Contexto Académico

> **Materia:** E-CED-2 · Data Centers  
> **Universidad:** Universidad Politécnica de Yucatán (UPY)  
> **Unidades cubiertas:** U3 (Operaciones, Energía, Seguridad) · U4 (Mercado, Tecnologías Emergentes)  
> **Año:** 2026
