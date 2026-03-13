"""
Sistema de Templates - 50 Escenarios de Arquitectura Bancaria
=============================================================
Templates completos para todos los escenarios de cumplimiento normativo
"""

from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from agent_principal import DomainArea, PlatformType, CloudProvider, TemplateScenario


class TemplateManager:
    """Gestor de templates de arquitectura bancaria"""

    def __init__(self):
        self.templates: Dict[str, TemplateScenario] = {}
        self._load_all_templates()

    def _load_all_templates(self):
        """Carga los 50 escenarios de templates"""

        # ==================== TARJETAS (8 templates) ====================
        self.templates["TAR-001"] = TemplateScenario(
            id="TAR-001",
            title="Emisión de Tarjetas Débito/Crédito",
            description="Arquitectura para sistema de emisión de tarjetas con tokenización",
            domain=DomainArea.TARJETAS,
            platforms=[PlatformType.BACKEND, PlatformType.WEB, PlatformType.MOVIL],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=[
                "PCI DSS 4.0",
                "EMV",
                "Visa VCIS",
                "Mastercard MIP",
            ],
            components=["Card Management System", "Tokenization Service", "HSM", "PKI"],
            architecture_diagram="cards_issuance.png",
            implementation_notes="Usar Thales Luna HSM para gestión de claves EMV",
            risk_level="CRITICAL",
            complexity="HIGH",
        )

        self.templates["TAR-002"] = TemplateScenario(
            id="TAR-002",
            title="Procesamiento POS Terminal",
            description="Arquitectura para terminales POS con comunicación EMV",
            domain=DomainArea.TARJETAS,
            platforms=[PlatformType.POS],
            cloud_providers=[
                CloudProvider.AWS,
                CloudProvider.AZURE,
                CloudProvider.GOOGLE,
            ],
            compliance_requirements=["PCI DSS 4.0", "EMV Level 1/2", "PCI PTS"],
            components=["POS Terminal", "Acquirer Gateway", "Encryption Module", "TMS"],
            architecture_diagram="pos_processing.png",
            implementation_notes="Implementar DUKPT o TDES para cifrado POS",
            risk_level="CRITICAL",
            complexity="HIGH",
        )

        self.templates["TAR-003"] = TemplateScenario(
            id="TAR-003",
            title="Tokenización de Tarjetas",
            description="Sistema de tokenización para pagos digitales",
            domain=DomainArea.TARJETAS,
            platforms=[PlatformType.WEB, PlatformType.MOVIL, PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0", "Tokenization Standards"],
            components=["Token Vault", "Cryptogram Server", "Token Requestor"],
            architecture_diagram="tokenization.png",
            implementation_notes="Separar token vault en red aislada",
            risk_level="HIGH",
            complexity="MEDIUM",
        )

        self.templates["TAR-004"] = TemplateScenario(
            id="TAR-004",
            title="Mobile Wallet NFC",
            description="Arquitectura para billeteras móviles con HCE/NFC",
            domain=DomainArea.TARJETAS,
            platforms=[PlatformType.MOVIL],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=[
                "PCI DSS 4.0",
                "EMV Contactless",
                "Google Pay/Apple Pay",
            ],
            components=["HCE Service", "Secure Element", "Token Provider", "APS"],
            architecture_diagram="mobile_wallet.png",
            implementation_notes="Usar TEE para almacenamiento de credenciales",
            risk_level="HIGH",
            complexity="HIGH",
        )

        self.templates["TAR-005"] = TemplateScenario(
            id="TAR-005",
            title="3DSecure 2.0 Authentication",
            description="Sistema de autenticación 3D Secure para transacciones online",
            domain=DomainArea.TARJETAS,
            platforms=[PlatformType.WEB, PlatformType.MOVIL],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0", "3D Secure 2.0", "EMV 3DS"],
            components=["3DS Server", "DS Repository", "ACS", "Browser/SDK"],
            architecture_diagram="3dsecure.png",
            implementation_notes="Implementar biometric authentication para fallback",
            risk_level="MEDIUM",
            complexity="MEDIUM",
        )

        self.templates["TAR-006"] = TemplateScenario(
            id="TAR-006",
            title="Card Not Present (CNP) Processing",
            description="Procesamiento de transacciones sin tarjeta presente",
            domain=DomainArea.TARJETAS,
            platforms=[PlatformType.WEB, PlatformType.MOVIL, PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0", "AVS", "CVV2"],
            components=["Payment Gateway", "Fraud Detection", "Risk Engine"],
            architecture_diagram="cnp_processing.png",
            implementation_notes="ML para detección de fraude en tiempo real",
            risk_level="HIGH",
            complexity="MEDIUM",
        )

        self.templates["TAR-007"] = TemplateScenario(
            id="TAR-007",
            title="Prepaid Cards Management",
            description="Gestión de tarjetas prepagadas con reload",
            domain=DomainArea.TARJETAS,
            platforms=[PlatformType.WEB, PlatformType.MOVIL, PlatformType.POS],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0", "AML/KYC", "Regulatory"],
            components=["Prepaid Platform", "Load Service", "Balance Management"],
            architecture_diagram="prepaid_cards.png",
            implementation_notes="Cumplimiento con regulaciones de dinero electrónico",
            risk_level="MEDIUM",
            complexity="MEDIUM",
        )

        self.templates["TAR-008"] = TemplateScenario(
            id="TAR-008",
            title="Virtual Card Generation",
            description="Generación de tarjetas virtuales para comercio electrónico",
            domain=DomainArea.TARJETAS,
            platforms=[PlatformType.WEB, PlatformType.MOVIL, PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0"],
            components=["Virtual Card Engine", "Dynamic CVV", "Expiration Manager"],
            architecture_diagram="virtual_cards.png",
            implementation_notes="Límites transaccionales configurables por cliente",
            risk_level="MEDIUM",
            complexity="MEDIUM",
        )

        # ==================== PAGOS (7 templates) ====================
        self.templates["PAG-001"] = TemplateScenario(
            id="PAG-001",
            title="Switch de Pagos ISO 8583",
            description="Switch central de procesamiento de pagos ISO 8583",
            domain=DomainArea.PAGOS,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["ISO 8583", "PCI DSS 4.0"],
            components=[
                "Message Switch",
                "Router",
                "Authorization Engine",
                "Settlement",
            ],
            architecture_diagram="iso8583_switch.png",
            implementation_notes="Alta disponibilidad con split-brain avoidance",
            risk_level="CRITICAL",
            complexity="HIGH",
        )

        self.templates["PAG-002"] = TemplateScenario(
            id="PAG-002",
            title="ACH/Transferencias NACHA",
            description="Sistema de transferencias ACH y pagos por lotes",
            domain=DomainArea.PAGOS,
            platforms=[PlatformType.BACKEND, PlatformType.WEB],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["ISO 20022", "NACHA", "ACH"],
            components=[
                "ACH Processor",
                "Batch Handler",
                "Reconciliation",
                "Audit Trail",
            ],
            architecture_diagram="ach_processing.png",
            implementation_notes="Validación de cuentas con ACH",
            risk_level="HIGH",
            complexity="MEDIUM",
        )

        self.templates["PAG-003"] = TemplateScenario(
            id="PAG-003",
            title="RTGS/Transferencias en Tiempo Real",
            description="Sistema de transferencias en tiempo real",
            domain=DomainArea.PAGOS,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["ISO 20022", "SWIFT gpi", "BCRA"],
            components=["RTGS Core", "Liquidity Management", "Queue Manager"],
            architecture_diagram="rtgs_system.png",
            implementation_notes="Integración con BCRA/Banco Central",
            risk_level="CRITICAL",
            complexity="HIGH",
        )

        self.templates["PAG-004"] = TemplateScenario(
            id="PAG-004",
            title="SWIFT MT/MX Messages",
            description="Procesamiento de mensajes SWIFT MT y MX",
            domain=DomainArea.PAGOS,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["SWIFT CSP", "ISO 15000", "ISO 20022"],
            components=["SWIFT Gateway", "Message Validator", "Security Module"],
            architecture_diagram="swift_processing.png",
            implementation_notes="Cumplimiento con SWIFT Customer Security Programme",
            risk_level="CRITICAL",
            complexity="HIGH",
        )

        self.templates["PAG-005"] = TemplateScenario(
            id="PAG-005",
            title="Cross-Border Payments",
            description="Sistema de pagos transfronterizos",
            domain=DomainArea.PAGOS,
            platforms=[PlatformType.BACKEND, PlatformType.WEB, PlatformType.MOVIL],
            cloud_providers=[
                CloudProvider.AWS,
                CloudProvider.AZURE,
                CloudProvider.GOOGLE,
            ],
            compliance_requirements=["ISO 20022", "SWIFT gpi", "FATF", "AML"],
            components=["Correspondent Bank", "FX Service", "Compliance Check"],
            architecture_diagram="cross_border.png",
            implementation_notes="Sanctions screening en tiempo real",
            risk_level="CRITICAL",
            complexity="HIGH",
        )

        self.templates["PAG-006"] = TemplateScenario(
            id="PAG-006",
            title="Payment Gateway API",
            description="Gateway de pagos RESTful para comercios",
            domain=DomainArea.PAGOS,
            platforms=[PlatformType.WEB, PlatformType.MOVIL, PlatformType.BACKEND],
            cloud_providers=[
                CloudProvider.AWS,
                CloudProvider.AZURE,
                CloudProvider.GOOGLE,
            ],
            compliance_requirements=["PCI DSS 4.0", "OWASP API Security"],
            components=["API Gateway", "Payment Processor", "Token Vault", "Webhooks"],
            architecture_diagram="payment_gateway.png",
            implementation_notes="Rate limiting y idempotency keys",
            risk_level="HIGH",
            complexity="MEDIUM",
        )

        self.templates["PAG-007"] = TemplateScenario(
            id="PAG-007",
            title="QR Code Payments (PIX/SPQR)",
            description="Sistema de pagos por QR codes",
            domain=DomainArea.PAGOS,
            platforms=[PlatformType.MOVIL, PlatformType.POS],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PIX Brazil", "SPQR", "ISO 20022"],
            components=["QR Generator", "QR Reader", "Payment Router"],
            architecture_diagram="qr_payments.png",
            implementation_notes="Integración con infraestructura de pagos local",
            risk_level="MEDIUM",
            complexity="MEDIUM",
        )

        # ==================== SEGURIDAD (8 templates) ====================
        self.templates["SEG-001"] = TemplateScenario(
            id="SEG-001",
            title="HSM Infrastructure",
            description="Infraestructura de Hardware Security Modules",
            domain=DomainArea.SEGURIDAD,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0", "FIPS 140-2 Level 3"],
            components=["Thales Luna HSM", "AWS CloudHSM", "Key Management"],
            architecture_diagram="hsm_infrastructure.png",
            implementation_notes="HSM en cluster activo-activo con failover",
            risk_level="CRITICAL",
            complexity="HIGH",
        )

        self.templates["SEG-002"] = TemplateScenario(
            id="SEG-002",
            title="PKI Infrastructure",
            description="Infraestructura de PKI para certificados digitales",
            domain=DomainArea.SEGURIDAD,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PKI", "X.509", "OCSP"],
            components=["Certificate Authority", "OCSP Responder", "CRL Distribution"],
            architecture_diagram="pki_infrastructure.png",
            implementation_notes="CA raíz offline para seguridad",
            risk_level="HIGH",
            complexity="HIGH",
        )

        self.templates["SEG-003"] = TemplateScenario(
            id="SEG-003",
            title="OAuth 2.0 / OpenID Connect",
            description="Sistema de autenticación y autorización OAuth2/OIDC",
            domain=DomainArea.SEGURIDAD,
            platforms=[PlatformType.WEB, PlatformType.MOVIL, PlatformType.BACKEND],
            cloud_providers=[
                CloudProvider.AWS,
                CloudProvider.AZURE,
                CloudProvider.GOOGLE,
            ],
            compliance_requirements=["OAuth 2.0", "OpenID Connect", "FAPI"],
            components=["Authorization Server", "Token Endpoint", "UserInfo Endpoint"],
            architecture_diagram="oauth_oidc.png",
            implementation_notes="Implementar PKCE para clientes móviles",
            risk_level="HIGH",
            complexity="MEDIUM",
        )

        self.templates["SEG-004"] = TemplateScenario(
            id="SEG-004",
            title="SAML SSO Enterprise",
            description="Single Sign-On con SAML para aplicaciones empresariales",
            domain=DomainArea.SEGURIDAD,
            platforms=[PlatformType.WEB, PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["SAML 2.0", "OAuth 2.0"],
            components=["IdP", "SP Integration", "Attribute Authority"],
            architecture_diagram="saml_sso.png",
            implementation_notes="Certificados firmados con algoritmo SHA-256",
            risk_level="MEDIUM",
            complexity="MEDIUM",
        )

        self.templates["SEG-005"] = TemplateScenario(
            id="SEG-005",
            title="TLS 1.3 Implementation",
            description="Implementación de TLS 1.3 con mTLS",
            domain=DomainArea.SEGURIDAD,
            platforms=[
                PlatformType.WEB,
                PlatformType.MOVIL,
                PlatformType.BACKEND,
                PlatformType.POS,
            ],
            cloud_providers=[
                CloudProvider.AWS,
                CloudProvider.AZURE,
                CloudProvider.GOOGLE,
            ],
            compliance_requirements=["PCI DSS 4.0", "TLS 1.3"],
            components=["TLS Proxy", "Certificate Management", "mTLS Handshake"],
            architecture_diagram="tls_implementation.png",
            implementation_notes="Certificate pinning para aplicaciones móviles",
            risk_level="HIGH",
            complexity="MEDIUM",
        )

        self.templates["SEG-006"] = TemplateScenario(
            id="SEG-006",
            title="Zero Trust Architecture",
            description="Arquitectura Zero Trust para red bancaria",
            domain=DomainArea.SEGURIDAD,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[
                CloudProvider.AWS,
                CloudProvider.AZURE,
                CloudProvider.GOOGLE,
            ],
            compliance_requirements=["NIST Zero Trust", "PCI DSS 4.0"],
            components=["Identity Proxy", "Policy Engine", "Continuous Validation"],
            architecture_diagram="zero_trust.png",
            implementation_notes="Microsegmentación de red",
            risk_level="HIGH",
            complexity="HIGH",
        )

        self.templates["SEG-007"] = TemplateScenario(
            id="SEG-007",
            title="Secrets Management",
            description="Gestión de secretos y credenciales",
            domain=DomainArea.SEGURIDAD,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[
                CloudProvider.AWS,
                CloudProvider.AZURE,
                CloudProvider.GOOGLE,
            ],
            compliance_requirements=["PCI DSS 4.0", "SOC 2"],
            components=["Vault", "Secret Engine", "Audit Logs"],
            architecture_diagram="secrets_management.png",
            implementation_notes="Rotación automática de secretos",
            risk_level="HIGH",
            complexity="MEDIUM",
        )

        self.templates["SEG-008"] = TemplateScenario(
            id="SEG-008",
            title="WAF/ DDoS Protection",
            description="Web Application Firewall y protección DDoS",
            domain=DomainArea.SEGURIDAD,
            platforms=[PlatformType.WEB, PlatformType.MOVIL],
            cloud_providers=[
                CloudProvider.AWS,
                CloudProvider.AZURE,
                CloudProvider.GOOGLE,
            ],
            compliance_requirements=["OWASP", "PCI DSS 4.0"],
            components=["WAF Rules", "DDoS Protection", "Bot Management"],
            architecture_diagram="waf_ddos.png",
            implementation_notes="Reglas OWASP Top 10 actualizadas",
            risk_level="HIGH",
            complexity="MEDIUM",
        )

        # ==================== OBSERVABILIDAD (6 templates) ====================
        self.templates["OBS-001"] = TemplateScenario(
            id="OBS-001",
            title="Splunk SIEM Integration",
            description="Integración de Splunk como SIEM bancario",
            domain=DomainArea.OBSERVABILIDAD,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0", "ISO 27001", "SOC 2"],
            components=["Splunk Enterprise", "Forwarders", "ES App", "UEBA"],
            architecture_diagram="splunk_siem.png",
            implementation_notes="Retención de logs 7 años para PCI",
            risk_level="HIGH",
            complexity="HIGH",
        )

        self.templates["OBS-002"] = TemplateScenario(
            id="OBS-002",
            title="Dynatrace APM",
            description="Application Performance Monitoring con Dynatrace",
            domain=DomainArea.OBSERVABILIDAD,
            platforms=[PlatformType.WEB, PlatformType.MOVIL, PlatformType.BACKEND],
            cloud_providers=[
                CloudProvider.AWS,
                CloudProvider.AZURE,
                CloudProvider.GOOGLE,
            ],
            compliance_requirements=["ISO 27001", "SOC 2"],
            components=["OneAgent", "Synthetic Monitoring", "AI Engine"],
            architecture_diagram="dynatrace_apm.png",
            implementation_notes="APM para transacciones financieras críticas",
            risk_level="MEDIUM",
            complexity="MEDIUM",
        )

        self.templates["OBS-003"] = TemplateScenario(
            id="OBS-003",
            title="Prometheus + Grafana",
            description="Stack de métricas open source",
            domain=DomainArea.OBSERVABILIDAD,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[
                CloudProvider.AWS,
                CloudProvider.AZURE,
                CloudProvider.GOOGLE,
            ],
            compliance_requirements=["ISO 27001"],
            components=["Prometheus", "Grafana", "Alertmanager", "Exporters"],
            architecture_diagram="prometheus_grafana.png",
            implementation_notes="HA setup con Thanos/Cortex",
            risk_level="MEDIUM",
            complexity="MEDIUM",
        )

        self.templates["OBS-004"] = TemplateScenario(
            id="OBS-004",
            title="ELK Stack Logging",
            description="Centralización de logs con Elasticsearch/Logstash/Kibana",
            domain=DomainArea.OBSERVABILIDAD,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0", "ISO 27001"],
            components=["Elasticsearch", "Logstash", "Kibana", "Beats"],
            architecture_diagram="elk_stack.png",
            implementation_notes="Cifrado en tránsito y en reposo",
            risk_level="MEDIUM",
            complexity="MEDIUM",
        )

        self.templates["OBS-005"] = TemplateScenario(
            id="OBS-005",
            title="Distributed Tracing",
            description="Trazabilidad distribuida con OpenTelemetry/Jaeger",
            domain=DomainArea.OBSERVABILIDAD,
            platforms=[PlatformType.BACKEND, PlatformType.MOVIL],
            cloud_providers=[
                CloudProvider.AWS,
                CloudProvider.AZURE,
                CloudProvider.GOOGLE,
            ],
            compliance_requirements=["ISO 27001"],
            components=["OpenTelemetry", "Jaeger", "Zipkin"],
            architecture_diagram="distributed_tracing.png",
            implementation_notes="Muestreo adaptativo para alto volumen",
            risk_level="LOW",
            complexity="MEDIUM",
        )

        self.templates["OBS-006"] = TemplateScenario(
            id="OBS-006",
            title="Real-time Alerting",
            description="Sistema de alertas en tiempo real",
            domain=DomainArea.OBSERVABILIDAD,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0", "SOC 2"],
            components=["Alert Manager", "PagerDuty", "Slack Integration"],
            architecture_diagram="alerting_system.png",
            implementation_notes="On-call rotation con escalation policies",
            risk_level="MEDIUM",
            complexity="LOW",
        )

        # ==================== BASES DE DATOS (6 templates) ====================
        self.templates["BDD-001"] = TemplateScenario(
            id="BDD-001",
            title="Oracle RAC HA",
            description="Base de datos Oracle Real Application Clusters",
            domain=DomainArea.BASES_DATOS,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0", "SOX"],
            components=["Oracle RAC", "ASM", "Data Guard", "GI"],
            architecture_diagram="oracle_rac.png",
            implementation_notes="Zero Data Loss con ASM",
            risk_level="CRITICAL",
            complexity="HIGH",
        )

        self.templates["BDD-002"] = TemplateScenario(
            id="BDD-002",
            title="PostgreSQL HA with Patroni",
            description="Alta disponibilidad PostgreSQL con Patroni",
            domain=DomainArea.BASES_DATOS,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[
                CloudProvider.AWS,
                CloudProvider.AZURE,
                CloudProvider.GOOGLE,
            ],
            compliance_requirements=["PCI DSS 4.0"],
            components=["PostgreSQL", "Patroni", "HAProxy", "Etcd"],
            architecture_diagram="postgresql_ha.png",
            implementation_notes="Streaming replication síncrono",
            risk_level="HIGH",
            complexity="MEDIUM",
        )

        self.templates["BDD-003"] = TemplateScenario(
            id="BDD-003",
            title="MongoDB Sharded Cluster",
            description="Cluster fragmentado de MongoDB",
            domain=DomainArea.BASES_DATOS,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0"],
            components=["Mongos", "Config Servers", "Shard Replicas"],
            architecture_diagram="mongodb_cluster.png",
            implementation_notes="Sharding por account_id",
            risk_level="HIGH",
            complexity="HIGH",
        )

        self.templates["BDD-004"] = TemplateScenario(
            id="BDD-004",
            title="Apache Cassandra Cluster",
            description="Base de datos NoSQL distribuida Cassandra",
            domain=DomainArea.BASES_DATOS,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0"],
            components=["Cassandra Nodes", "Gossip Protocol", "Snitch"],
            architecture_diagram="cassandra_cluster.png",
            implementation_notes="RF=3 con consistencia QUORUM",
            risk_level="HIGH",
            complexity="HIGH",
        )

        self.templates["BDD-005"] = TemplateScenario(
            id="BDD-005",
            title="Redis Cluster Caching",
            description="Cluster Redis para caching y sesiones",
            domain=DomainArea.BASES_DATOS,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0"],
            components=["Redis Cluster", "Sentinel", "Persistence"],
            architecture_diagram="redis_cluster.png",
            implementation_notes="AOF persistence para durabilidad",
            risk_level="MEDIUM",
            complexity="MEDIUM",
        )

        self.templates["BDD-006"] = TemplateScenario(
            id="BDD-006",
            title="Data Vault 2.0",
            description="Data Warehouse con arquitectura Data Vault",
            domain=DomainArea.BASES_DATOS,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["SOX", "GDPR"],
            components=["Hub", "Link", "Satellite", "Staging"],
            architecture_diagram="data_vault.png",
            implementation_notes="Hash keys para auditoría",
            risk_level="MEDIUM",
            complexity="HIGH",
        )

        # ==================== INTEGRACIÓN (7 templates) ====================
        self.templates["INT-001"] = TemplateScenario(
            id="INT-001",
            title="API Gateway Enterprise",
            description="Gateway de APIs empresarial",
            domain=DomainArea.INTEGRACION,
            platforms=[PlatformType.WEB, PlatformType.MOVIL, PlatformType.BACKEND],
            cloud_providers=[
                CloudProvider.AWS,
                CloudProvider.AZURE,
                CloudProvider.GOOGLE,
            ],
            compliance_requirements=["PCI DSS 4.0", "OWASP API Security"],
            components=["Apigee/AWS API Gateway", "Rate Limiting", "OAuth"],
            architecture_diagram="api_gateway.png",
            implementation_notes="Throttling por cliente",
            risk_level="HIGH",
            complexity="MEDIUM",
        )

        self.templates["INT-002"] = TemplateScenario(
            id="INT-002",
            title="Kafka Event Streaming",
            description="Plataforma de streaming de eventos con Kafka",
            domain=DomainArea.INTEGRACION,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0"],
            components=["Kafka Cluster", "Schema Registry", "Connect", "KSQL"],
            architecture_diagram="kafka_streaming.png",
            implementation_notes="Replication factor 3 mínimo",
            risk_level="HIGH",
            complexity="HIGH",
        )

        self.templates["INT-003"] = TemplateScenario(
            id="INT-003",
            title="RabbitMQ Messaging",
            description="Colas de mensajes RabbitMQ",
            domain=DomainArea.INTEGRACION,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0"],
            components=["RabbitMQ Cluster", "Mirrored Queues", "Federation"],
            architecture_diagram="rabbitmq.png",
            implementation_notes="HA queues para critical messages",
            risk_level="HIGH",
            complexity="MEDIUM",
        )

        self.templates["INT-004"] = TemplateScenario(
            id="INT-004",
            title="MuleSoft ESB",
            description="Enterprise Service Bus con MuleSoft",
            domain=DomainArea.INTEGRACION,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0"],
            components=["Mule Runtime", "API Manager", "Exchange"],
            architecture_diagram="mulesoft_esb.png",
            implementation_notes="Anypoint VPC para aislar tráfico",
            risk_level="HIGH",
            complexity="HIGH",
        )

        self.templates["INT-005"] = TemplateScenario(
            id="INT-005",
            title="REST API Design",
            description="Diseño de APIs RESTful bancarias",
            domain=DomainArea.INTEGRACION,
            platforms=[PlatformType.WEB, PlatformType.MOVIL, PlatformType.BACKEND],
            cloud_providers=[
                CloudProvider.AWS,
                CloudProvider.AZURE,
                CloudProvider.GOOGLE,
            ],
            compliance_requirements=["OpenAPI 3.0", "JSON:API", "RFC 7800"],
            components=["OpenAPI Spec", "JSON Schema", "HATEOAS"],
            architecture_diagram="rest_api.png",
            implementation_notes="Versioning via URL path",
            risk_level="MEDIUM",
            complexity="LOW",
        )

        self.templates["INT-006"] = TemplateScenario(
            id="INT-006",
            title="GraphQL Gateway",
            description="Gateway GraphQL para consultas complejas",
            domain=DomainArea.INTEGRACION,
            platforms=[PlatformType.WEB, PlatformType.MOVIL],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["OWASP GraphQL"],
            components=["Apollo Gateway", "Data Sources", "Schema Stitching"],
            architecture_diagram="graphql_gateway.png",
            implementation_notes="Query complexity analysis",
            risk_level="MEDIUM",
            complexity="MEDIUM",
        )

        self.templates["INT-007"] = TemplateScenario(
            id="INT-007",
            title="Batch Processing",
            description="Sistema de procesamiento por lotes",
            domain=DomainArea.INTEGRACION,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0"],
            components=["Apache Spark", "Airflow", "Data Lake"],
            architecture_diagram="batch_processing.png",
            implementation_notes="Ventanas de proceso fuera de hora",
            risk_level="MEDIUM",
            complexity="MEDIUM",
        )

        # ==================== CLOUD (8 templates) ====================
        self.templates["CLD-001"] = TemplateScenario(
            id="CLD-001",
            title="AWS Banking Architecture",
            description="Arquitectura bancaria en AWS",
            domain=DomainArea.CLOUD,
            platforms=[
                PlatformType.WEB,
                PlatformType.MOVIL,
                PlatformType.BACKEND,
                PlatformType.POS,
            ],
            cloud_providers=[CloudProvider.AWS],
            compliance_requirements=["PCI DSS 4.0", "AWS SOC", "ISO 27017"],
            components=["VPC", "EKS", "RDS", "CloudHSM", "WAF"],
            architecture_diagram="aws_banking.png",
            implementation_notes="AWS Control Tower para multi-account",
            risk_level="HIGH",
            complexity="HIGH",
        )

        self.templates["CLD-002"] = TemplateScenario(
            id="CLD-002",
            title="Azure Banking Architecture",
            description="Arquitectura bancaria en Azure",
            domain=DomainArea.CLOUD,
            platforms=[
                PlatformType.WEB,
                PlatformType.MOVIL,
                PlatformType.BACKEND,
                PlatformType.POS,
            ],
            cloud_providers=[CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0", "Azure Security Benchmark"],
            components=["VNet", "AKS", "SQL Database", "HSM", "Application Gateway"],
            architecture_diagram="azure_banking.png",
            implementation_notes="Azure Lighthouse para gestión multi-tenant",
            risk_level="HIGH",
            complexity="HIGH",
        )

        self.templates["CLD-003"] = TemplateScenario(
            id="CLD-003",
            title="Google Cloud Banking",
            description="Arquitectura bancaria en GCP",
            domain=DomainArea.CLOUD,
            platforms=[PlatformType.WEB, PlatformType.MOVIL, PlatformType.BACKEND],
            cloud_providers=[CloudProvider.GOOGLE],
            compliance_requirements=["PCI DSS 4.0", "SOC 2", "ISO 27017"],
            components=["VPC", "GKE", "Cloud SQL", "HSM", "Cloud Armor"],
            architecture_diagram="gcp_banking.png",
            implementation_notes="Shared VPC para organización",
            risk_level="HIGH",
            complexity="HIGH",
        )

        self.templates["CLD-004"] = TemplateScenario(
            id="CLD-004",
            title="Kubernetes Banking Cluster",
            description="Cluster Kubernetes para aplicaciones bancarias",
            domain=DomainArea.CLOUD,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[
                CloudProvider.AWS,
                CloudProvider.AZURE,
                CloudProvider.GOOGLE,
            ],
            compliance_requirements=["PCI DSS 4.0", "CIS Kubernetes"],
            components=["K8s Cluster", "Service Mesh", "Ingress", "Secrets Manager"],
            architecture_diagram="k8s_banking.png",
            implementation_notes="Pod Security Standards enforced",
            risk_level="HIGH",
            complexity="HIGH",
        )

        self.templates["CLD-005"] = TemplateScenario(
            id="CLD-005",
            title="Serverless Banking Functions",
            description="Arquitectura serverless para servicios bancarios",
            domain=DomainArea.CLOUD,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0"],
            components=["Lambda/Azure Functions", "API Gateway", "DynamoDB"],
            architecture_diagram="serverless.png",
            implementation_notes="VPC endpoints para acceso a recursos privados",
            risk_level="MEDIUM",
            complexity="MEDIUM",
        )

        self.templates["CLD-006"] = TemplateScenario(
            id="CLD-006",
            title="Multi-Cloud Strategy",
            description="Estrategia multi-cloud para continuidad",
            domain=DomainArea.CLOUD,
            platforms=[PlatformType.WEB, PlatformType.MOVIL, PlatformType.BACKEND],
            cloud_providers=[CloudProvider.MULTI],
            compliance_requirements=["PCI DSS 4.0", "CSA STAR"],
            components=["Terraform", "Cross-Cloud Networking", "DR"],
            architecture_diagram="multi_cloud.png",
            implementation_notes="Terraform como IaC",
            risk_level="HIGH",
            complexity="HIGH",
        )

        self.templates["CLD-007"] = TemplateScenario(
            id="CLD-007",
            title="Disaster Recovery Architecture",
            description="Arquitectura de disaster recovery",
            domain=DomainArea.CLOUD,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[
                CloudProvider.AWS,
                CloudProvider.AZURE,
                CloudProvider.GOOGLE,
            ],
            compliance_requirements=["PCI DSS 4.0", "RTO/RPO"],
            components=["Primary Site", "DR Site", "Replication", "Failover"],
            architecture_diagram="dr_architecture.png",
            implementation_notes="RPO < 5 min, RTO < 30 min",
            risk_level="CRITICAL",
            complexity="HIGH",
        )

        self.templates["CLD-008"] = TemplateScenario(
            id="CLD-008",
            title="Edge Computing for ATM/POS",
            description="Computación en borde para ATM y POS",
            domain=DomainArea.CLOUD,
            platforms=[PlatformType.POS, PlatformType.ATM],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0"],
            components=["Edge Runtime", "Local Cache", "Sync Manager"],
            architecture_diagram="edge_computing.png",
            implementation_notes="Offline capability con sync posterior",
            risk_level="HIGH",
            complexity="MEDIUM",
        )

        # ==================== COMPLIANCE (10 templates) ====================
        self.templates["CMP-001"] = TemplateScenario(
            id="CMP-001",
            title="PCI DSS 4.0 Compliance",
            description="Arquitectura completa PCI DSS 4.0",
            domain=DomainArea.COMPLIANCE,
            platforms=[
                PlatformType.WEB,
                PlatformType.MOVIL,
                PlatformType.BACKEND,
                PlatformType.POS,
            ],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0"],
            components=[
                "Network Segmentation",
                "Encryption",
                "Access Control",
                "Monitoring",
            ],
            architecture_diagram="pci_dss_4.png",
            implementation_notes="12 requisitos principales de PCI",
            risk_level="CRITICAL",
            complexity="HIGH",
        )

        self.templates["CMP-002"] = TemplateScenario(
            id="CMP-002",
            title="ISO 27001 ISMS",
            description="Sistema de gestión de seguridad ISO 27001",
            domain=DomainArea.COMPLIANCE,
            platforms=[PlatformType.WEB, PlatformType.MOVIL, PlatformType.BACKEND],
            cloud_providers=[
                CloudProvider.AWS,
                CloudProvider.AZURE,
                CloudProvider.GOOGLE,
            ],
            compliance_requirements=["ISO 27001"],
            components=["ISMS", "Risk Assessment", "Controls", "Audit"],
            architecture_diagram="iso27001.png",
            implementation_notes="Anexos A.5-A.18",
            risk_level="HIGH",
            complexity="HIGH",
        )

        self.templates["CMP-003"] = TemplateScenario(
            id="CMP-003",
            title="SOX Compliance",
            description="Cumplimiento Sarbanes-Oxley para sistemas financieros",
            domain=DomainArea.COMPLIANCE,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["SOX Section 404"],
            components=["Controls", "Audit Trail", "Change Management"],
            architecture_diagram="sox_compliance.png",
            implementation_notes="Documentación de controles",
            risk_level="CRITICAL",
            complexity="HIGH",
        )

        self.templates["CMP-004"] = TemplateScenario(
            id="CMP-004",
            title="GDPR/Privacy",
            description="Cumplimiento GDPR para datos de clientes",
            domain=DomainArea.COMPLIANCE,
            platforms=[PlatformType.WEB, PlatformType.MOVIL, PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["GDPR", "LGPD"],
            components=["Data Mapping", "Consent Manager", "DPA", "DSAR"],
            architecture_diagram="gdpr_compliance.png",
            implementation_notes="Derecho al olvido implementable",
            risk_level="HIGH",
            complexity="HIGH",
        )

        self.templates["CMP-005"] = TemplateScenario(
            id="CMP-005",
            title="BCRA Regulations",
            description="Cumplimiento regulaciones BCRA (Argentina)",
            domain=DomainArea.COMPLIANCE,
            platforms=[PlatformType.WEB, PlatformType.MOVIL, PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["BCRA", "UIF", "AML"],
            components=["Transaction Monitoring", "SAR/STR", "KYC"],
            architecture_diagram="bcra_compliance.png",
            implementation_notes="Reporte a UIF",
            risk_level="CRITICAL",
            complexity="HIGH",
        )

        self.templates["CMP-006"] = TemplateScenario(
            id="CMP-006",
            title="AML/KYC System",
            description="Sistema Anti-Money Laundering y KYC",
            domain=DomainArea.COMPLIANCE,
            platforms=[PlatformType.WEB, PlatformType.MOVIL, PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["AML", "KYC", "FATF"],
            components=["Transaction Screening", "Customer Due Diligence", "Sanctions"],
            architecture_diagram="aml_kyc.png",
            implementation_notes="PEP lists actualizadas",
            risk_level="CRITICAL",
            complexity="HIGH",
        )

        self.templates["CMP-007"] = TemplateScenario(
            id="CMP-007",
            title="SOC 2 Type II",
            description="Cumplimiento SOC 2 Type II",
            domain=DomainArea.COMPLIANCE,
            platforms=[PlatformType.WEB, PlatformType.MOVIL, PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["SOC 2 Type II"],
            components=["Security", "Availability", "Confidentiality"],
            architecture_diagram="soc2_compliance.png",
            implementation_notes="5 criterios de servicio Trust Services",
            risk_level="HIGH",
            complexity="MEDIUM",
        )

        self.templates["CMP-008"] = TemplateScenario(
            id="CMP-008",
            title="Penetration Testing",
            description="Programa de penetration testing continuo",
            domain=DomainArea.COMPLIANCE,
            platforms=[
                PlatformType.WEB,
                PlatformType.MOVIL,
                PlatformType.BACKEND,
                PlatformType.POS,
            ],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0", "OWASP"],
            components=["External PT", "Internal PT", "Web App Testing", "API Testing"],
            architecture_diagram="pentesting.png",
            implementation_notes="Reporte anual obligatorio",
            risk_level="HIGH",
            complexity="MEDIUM",
        )

        self.templates["CMP-009"] = TemplateScenario(
            id="CMP-009",
            title="Vulnerability Management",
            description="Programa de gestión de vulnerabilidades",
            domain=DomainArea.COMPLIANCE,
            platforms=[
                PlatformType.WEB,
                PlatformType.MOVIL,
                PlatformType.BACKEND,
                PlatformType.POS,
            ],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0", "ISO 27001"],
            components=["Scanner", "Patch Management", "Risk Ranking"],
            architecture_diagram="vuln_management.png",
            implementation_notes="Patch critical en 24-48h",
            risk_level="HIGH",
            complexity="MEDIUM",
        )

        self.templates["CMP-010"] = TemplateScenario(
            id="CMP-010",
            title="Security Operations Center",
            description="Centro de operaciones de seguridad",
            domain=DomainArea.COMPLIANCE,
            platforms=[PlatformType.BACKEND],
            cloud_providers=[CloudProvider.AWS, CloudProvider.AZURE],
            compliance_requirements=["PCI DSS 4.0", "ISO 27001", "SOC 2"],
            components=["SIEM", "SOAR", "Threat Intelligence", "Incident Response"],
            architecture_diagram="soc_banking.png",
            implementation_notes="24/7 monitoring",
            risk_level="HIGH",
            complexity="HIGH",
        )

    def get_template(self, template_id: str) -> Optional[TemplateScenario]:
        return self.templates.get(template_id)

    def search_templates(
        self,
        domain: Optional[DomainArea] = None,
        platform: Optional[PlatformType] = None,
        cloud: Optional[CloudProvider] = None,
        risk_level: Optional[str] = None,
    ) -> List[TemplateScenario]:
        results = []

        for template in self.templates.values():
            if domain and template.domain != domain:
                continue
            if platform and platform not in template.platforms:
                continue
            if cloud and cloud not in template.cloud_providers:
                continue
            if risk_level and template.risk_level != risk_level:
                continue
            results.append(template)

        return results

    def get_all_templates(self) -> List[TemplateScenario]:
        return list(self.templates.values())

    def get_compliance_matrix(self) -> Dict[str, List[str]]:
        matrix = {}
        for template_id, template in self.templates.items():
            for compliance in template.compliance_requirements:
                if compliance not in matrix:
                    matrix[compliance] = []
                matrix[compliance].append(template_id)
        return matrix
