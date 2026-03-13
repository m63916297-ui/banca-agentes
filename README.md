# 🏦 Banking Architecture Advisor

Sistema multiagente experto en arquitectura de soluciones bancarias y cumplimiento normativo para la industria financiera.

## Características

- **8 Agentes Especializados** en diferentes dominios bancarios
- **50 Templates de Arquitectura** para todos los escenarios
- **12 Controles de Seguridad** detallados
- **6 Especificaciones de Cifrado** bancario
- **12 Modelos de Amenazas** con vectores de ataque
- **Verificador de Cumplimiento** PCI DSS 4.0, ISO 27001, SOX, GDPR, BCRA
- **Asistente de Arquitectura** con recomendaciones personalizadas
- **Análisis de Riesgo** con visualizaciones interactivas
- **Cargador de Templates** para escenarios específicos

## 🛡️ Seguridad de Cifrado

### Algoritmos Implementados
| Algoritmo | Uso | Longitud | Cumplimiento |
|-----------|-----|----------|---------------|
| AES-256-GCM | Datos en reposo | 256 bits | PCI DSS 4.0, FIPS 140-2 |
| AES-256-CBC | Legacy encryption | 256 bits | PCI DSS 4.0 |
| ChaCha20-Poly1305 | TLS 1.3 | 256 bits | RFC 8439 |
| RSA-4096 | Claves asimétricas | 4096 bits | FIPS 140-2 |
| ECC P-384 | Firmas digitales | 384 bits | NSA Suite B |

### Gestión de Claves
- **HSM**: Thales Luna, AWS CloudHSM, Azure Key Vault, GCP Cloud HSM
- **Rotación**: 90 días simétrico, 1 año asimétrico
- **FIPS 140-2 Level 3+** para almacenamiento de claves

## 🎯 Vectores de Ataque Cubiertos

1. **SQL Injection** - Mitigación: WAF, SAST, Consultas parametrizadas
2. **Cross-Site Scripting (XSS)** - Mitigación: CSP, validación de entrada
3. **Man-in-the-Middle** - Mitigación: TLS 1.3, certificate pinning
4. **DDoS** - Mitigación: Cloudflare, AWS Shield, rate limiting
5. **Carding/Fraud** - Mitigación: Tokenización, 3D Secure, ML
6. **Credential Stuffing** - Mitigación: MFA, password policies
7. **Insider Threat** - Mitigación: DLP, UEBA, segmentación
8. **API Abuse** - Mitigación: API Gateway, rate limiting
9. **Malware/Ransomware** - Mitigación: EDR, backup, endpoint protection
10. **Social Engineering** - Mitigación: Training, verification
11. **Supply Chain** - Mitigación: SBOM, dependency scanning
12. **Zero-Day** - Mitigación: Defense in depth, behavioral detection

## 🛡️ Controles de Seguridad

| ID | Control | Prioridad |
|----|---------|-----------|
| SC-001 | Cifrado AES-256-GCM en reposo | CRITICAL |
| SC-002 | TLS 1.3 en tránsito | CRITICAL |
| SC-003 | Gestión de claves HSM | CRITICAL |
| SC-004 | Autenticación Multifactor | CRITICAL |
| SC-005 | Tokenización de tarjetas | CRITICAL |
| SC-006 | Web Application Firewall | HIGH |
| SC-007 | Segmentación de red | CRITICAL |
| SC-008 | IDS/IPS | HIGH |
| SC-009 | Protección DDoS | HIGH |
| SC-010 | Secure SDLC | HIGH |
| SC-011 | Logging y monitoreo | CRITICAL |
| SC-012 | Plan de respuesta a incidentes | CRITICAL |

## Áreas de Especialización

### 🏦 Tarjetas y Pagos
- Emisión de Tarjetas Débito/Crédito
- Procesamiento POS Terminal
- Tokenización de Tarjetas
- Mobile Wallet NFC
- 3DSecure 2.0
- EMV, ISO 8583, ISO 20022

### 🔐 Seguridad
- HSM Infrastructure
- PKI Infrastructure
- OAuth 2.0 / OpenID Connect
- SAML SSO
- TLS 1.3 Implementation
- Zero Trust Architecture

### 📊 Observabilidad
- Splunk SIEM
- Dynatrace APM
- Prometheus + Grafana
- ELK Stack
- Distributed Tracing

### 🗄️ Bases de Datos
- Oracle RAC HA
- PostgreSQL HA (Patroni)
- MongoDB Sharded
- Cassandra Cluster
- Redis Cluster

### ☁️ Cloud
- AWS Banking Architecture
- Azure Banking Architecture
- Google Cloud Banking
- Kubernetes Clusters
- Multi-Cloud Strategy
- Disaster Recovery

## Frameworks de Cumplimiento Soportados

- **PCI DSS 4.0** - Payment Card Industry Data Security Standard
- **ISO 27001** - Information Security Management
- **ISO 8583** - Financial Card Messages
- **ISO 20022** - Financial Messages XML
- **SOX** - Sarbanes-Oxley Act
- **GDPR** - General Data Protection Regulation
- **BCRA** - Banco Central República Argentina
- **NIST 800-53** - Security Controls
- **OWASP** - Application Security

## Instalación Local

```bash
# Clonar el repositorio
git clone <repo-url>
cd banca

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar aplicación
streamlit run app.py
```

## Despliegue en Streamlit Cloud

1. Crear cuenta en [Streamlit Cloud](https://streamlit.io/cloud)
2. Conectar repositorio GitHub
3. Seleccionar branch y archivo `banca/app.py`
4. Configurar secrets si es necesario
5. Deploy!

## Uso

1. **Seguridad**: Explore controles de seguridad, especificaciones de cifrado y modelos de amenazas
2. **Seleccionar Escenario**: Use los filtros del sidebar
3. **Explorar Templates**: Navegue por los 50 escenarios disponibles
4. **Verificar Cumplimiento**: Complete el checklist de requisitos
5. **Obtener Recomendaciones**: Use el asistente de arquitectura
6. **Cargar Templates**: Seleccione un template específico para ver detalles

## Arquitectura del Sistema

```
banca/
├── app.py                 # Aplicación principal Streamlit
├── agent_principal.py     # Agente principal de arquitectura + seguridad
├── templates.py          # 50 templates de escenarios
├── requirements.txt     # Dependencias Python
├── Dockerfile          # Contenedor Docker
├── .streamlit/
│   └── config.toml     # Configuración Streamlit
└── cloud_config.yaml   # Configuración cloud
```

## Tecnologías

- **Frontend**: Streamlit, Plotly
- **Backend**: Python 3.9+
- **Cloud**: AWS, Azure, Google Cloud

## Licencia

MIT License - Uso educativo y profesional

## Autor

Sistema desarrollado con 20 años de experiencia en:
- Arquitectura de Soluciones Bancarias
- Ciberseguridad Financiera
- Cumplimiento Normativo PCI DSS
- Auditoría de Sistemas de Pago
- Diseño de Infraestructura Crítica
- Ethical Hacking y Penetration Testing
- Threat Modeling y Análisis de Riesgo
- Criptografía Aplicada
