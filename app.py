"""
Banking Architecture Advisor - Streamlit Cloud App
===================================================
Sistema multiagente para asesoría en arquitectura y cumplimiento normativo bancario
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from typing import Dict, List, Any, Optional
import json

from agent_principal import (
    BankingArchitectureAgent,
    DomainArea,
    PlatformType,
    CloudProvider,
)
from templates import TemplateManager

st.set_page_config(
    page_title="🏦 Banking Architecture Advisor",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)


class BankingAdvisorApp:
    def __init__(self):
        self.agent = BankingArchitectureAgent()
        self.template_manager = TemplateManager()

    def render_header(self):
        st.title("🏦 Banking Architecture Advisor")
        st.markdown("### Sistema Multiagente de Arquitectura y Cumplimiento Normativo")
        st.markdown(
            f"**Experiencia:** {self.agent.experience_years} años en ciberseguridad y arquitectura bancaria"
        )

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Templates", len(self.template_manager.templates))
        with col2:
            st.metric("Agentes Especializados", len(self.agent.capabilities))
        with col3:
            st.metric("Frameworks", "PCI DSS 4.0, ISO 27001, SOX")

        st.divider()

    def render_sidebar(self):
        st.sidebar.title("⚙️ Configuración")

        st.sidebar.header("🎯 Selección de Escenario")

        domain = st.sidebar.selectbox(
            "Área de Dominio",
            options=[d.value.capitalize() for d in DomainArea] + ["Todos"],
            index=0,
        )

        platform = st.sidebar.selectbox(
            "Plataforma",
            options=[p.value.capitalize() for p in PlatformType] + ["Todos"],
            index=0,
        )

        cloud = st.sidebar.selectbox(
            "Proveedor Cloud",
            options=[c.value.capitalize() for c in CloudProvider] + ["Todos"],
            index=0,
        )

        st.sidebar.header("📊 Dashboard")
        show_compliance = st.sidebar.checkbox("Matriz de Cumplimiento", value=True)
        show_risk = st.sidebar.checkbox("Análisis de Riesgo", value=True)

        return {
            "domain": domain,
            "platform": platform,
            "cloud": cloud,
            "show_compliance": show_compliance,
            "show_risk": show_risk,
        }

    def render_agents_section(self):
        st.header("🤖 Agentes Especializados")

        cols = st.columns(4)
        domains = list(self.agent.capabilities.keys())

        for i, (key, cap) in enumerate(self.agent.capabilities.items()):
            with cols[i % 4]:
                with st.expander(f"{cap.name}", expanded=False):
                    st.markdown(f"**Descripción:** {cap.description}")
                    st.markdown(f"**Keywords:** {', '.join(cap.keywords[:5])}")
                    st.markdown(
                        f"**Frameworks:** {', '.join(cap.compliance_frameworks[:3])}"
                    )
                    st.markdown(f"**Templates:** {cap.templates_count}")

    def render_templates_section(self, filters: Dict):
        st.header("📋 Catálogo de Templates")

        all_templates = self.template_manager.get_all_templates()

        col_filter1, col_filter2, col_filter3 = st.columns(3)
        with col_filter1:
            risk_filter = st.multiselect(
                "Nivel de Riesgo",
                options=["CRITICAL", "HIGH", "MEDIUM", "LOW"],
                default=["CRITICAL", "HIGH", "MEDIUM", "LOW"],
            )
        with col_filter2:
            complexity_filter = st.multiselect(
                "Complejidad",
                options=["HIGH", "MEDIUM", "LOW"],
                default=["HIGH", "MEDIUM", "LOW"],
            )
        with col_filter3:
            compliance_filter = st.multiselect(
                "Cumplimiento",
                options=[
                    "PCI DSS 4.0",
                    "ISO 27001",
                    "SOX",
                    "ISO 8583",
                    "ISO 20022",
                    "GDPR",
                    "BCRA",
                ],
                default=["PCI DSS 4.0"],
            )

        filtered_templates = [
            t
            for t in all_templates
            if t.risk_level in risk_filter
            and t.complexity in complexity_filter
            and any(c in compliance_filter for c in t.compliance_requirements)
        ]

        st.markdown(f"**Templates encontrados:** {len(filtered_templates)}")

        if filtered_templates:
            for template in filtered_templates:
                with st.expander(f"{template.id} - {template.title}", expanded=False):
                    col1, col2 = st.columns([3, 1])
                    with col1:
                        st.markdown(f"**Descripción:** {template.description}")
                        st.markdown(
                            f"**Plataformas:** {', '.join([p.value for p in template.platforms])}"
                        )
                        st.markdown(
                            f"**Cloud:** {', '.join([c.value for c in template.cloud_providers])}"
                        )
                        st.markdown(
                            f"**Componentes:** {', '.join(template.components)}"
                        )
                        st.markdown(f"**Notas:** {template.implementation_notes}")
                    with col2:
                        self._render_risk_badge(template.risk_level)
                        st.markdown("---")
                        self._render_complexity_badge(template.complexity)
                        st.markdown("---")
                        st.markdown("**Cumplimiento:**")
                        for comp in template.compliance_requirements[:3]:
                            st.markdown(f"- {comp}")
        else:
            st.warning("No se encontraron templates con los filtros seleccionados")

    def _render_risk_badge(self, risk: str):
        colors = {"CRITICAL": "🔴", "HIGH": "🟠", "MEDIUM": "🟡", "LOW": "🟢"}
        st.markdown(f"**Riesgo:** {colors.get(risk, '')} {risk}")

    def _render_complexity_badge(self, complexity: str):
        colors = {"HIGH": "🔴", "MEDIUM": "🟡", "LOW": "🟢"}
        st.markdown(f"**Complejidad:** {colors.get(complexity, '')} {complexity}")

    def render_compliance_matrix(self):
        st.header("📊 Matriz de Cumplimiento")

        matrix = self.template_manager.get_compliance_matrix()

        compliance_data = []
        for compliance, templates in matrix.items():
            for t in templates:
                template = self.template_manager.get_template(t)
                if template:
                    compliance_data.append(
                        {
                            "Framework": compliance,
                            "Template": t,
                            "Title": template.title,
                            "Risk": template.risk_level,
                            "Domain": template.domain.value,
                        }
                    )

        df = pd.DataFrame(compliance_data)

        if not df.empty:
            fig = px.scatter(
                df,
                x="Framework",
                y="Template",
                color="Risk",
                size=df["Risk"].map(
                    {"CRITICAL": 20, "HIGH": 15, "MEDIUM": 10, "LOW": 5}
                ),
                hover_data=["Title"],
                color_discrete_map={
                    "CRITICAL": "red",
                    "HIGH": "orange",
                    "MEDIUM": "yellow",
                    "LOW": "green",
                },
                title="Matriz de Cumplimiento: Frameworks vs Templates",
            )
            st.plotly_chart(fig, use_container_width=True)

            st.subheader("Resumen por Framework")
            summary = (
                df.groupby("Framework")
                .agg({"Template": "count", "Risk": lambda x: list(x)})
                .reset_index()
            )
            summary.columns = ["Framework", "Total Templates", "Riesgos"]
            st.dataframe(summary, use_container_width=True)

    def render_risk_analysis(self):
        st.header("🎯 Análisis de Riesgo")

        all_templates = self.template_manager.get_all_templates()

        risk_data = []
        for t in all_templates:
            risk_data.append(
                {
                    "ID": t.id,
                    "Título": t.title,
                    "Dominio": t.domain.value,
                    "Riesgo": t.risk_level,
                    "Complejidad": t.complexity,
                }
            )

        df = pd.DataFrame(risk_data)

        col1, col2 = st.columns(2)

        with col1:
            risk_counts = df["Riesgo"].value_counts()
            fig_pie = px.pie(
                values=risk_counts.values,
                names=risk_counts.index,
                title="Distribución por Nivel de Riesgo",
                color=risk_counts.index,
                color_discrete_map={
                    "CRITICAL": "red",
                    "HIGH": "orange",
                    "MEDIUM": "yellow",
                    "LOW": "green",
                },
            )
            st.plotly_chart(fig_pie, use_container_width=True)

        with col2:
            domain_risk = df.groupby(["Dominio", "Riesgo"]).size().unstack(fill_value=0)
            fig_bar = px.bar(
                domain_risk,
                title="Riesgo por Dominio",
                barmode="group",
                color_discrete_map={
                    "CRITICAL": "red",
                    "HIGH": "orange",
                    "MEDIUM": "yellow",
                    "LOW": "green",
                },
            )
            st.plotly_chart(fig_bar, use_container_width=True)

        st.subheader("Templates con Riesgo CRITICAL")
        critical = df[df["Riesgo"] == "CRITICAL"].sort_values("Dominio")
        if not critical.empty:
            for _, row in critical.iterrows():
                with st.expander(f"🚨 {row['ID']} - {row['Título']}"):
                    st.markdown(f"**Dominio:** {row['Dominio']}")
                    st.markdown(f"**Complejidad:** {row['Complejidad']}")

    def render_compliance_checker(self):
        st.header("✅ Verificador de Cumplimiento")

        with st.form("compliance_check"):
            st.subheader("Configurar Evaluación")

            col1, col2 = st.columns(2)
            with col1:
                selected_frameworks = st.multiselect(
                    "Frameworks de Cumplimiento",
                    options=[
                        "PCI DSS 4.0",
                        "ISO 8583",
                        "ISO 20022",
                        "ISO 27001",
                        "SOX",
                        "GDPR",
                        "BCRA",
                    ],
                    default=["PCI DSS 4.0"],
                )
            with col2:
                selected_domain = st.selectbox(
                    "Dominio del Sistema",
                    options=[d.value.capitalize() for d in DomainArea],
                )

            st.subheader("Autoevaluación de Requisitos")

            requirements = {
                "PCI DSS 4.0": [
                    ("pci_1", "Firewall configurado con reglas específicas"),
                    ("pci_2", "Credenciales por defecto cambiadas"),
                    ("pci_3", "Datos de titulares de tarjetas cifrados (AES-256)"),
                    ("pci_4", "Cifrado en tránsito (TLS 1.3)"),
                    ("pci_5", "Solución antimalware implementada"),
                    ("pci_6", "Sistemas parcheados y seguros"),
                    ("pci_7", "Control de acceso basado en roles (RBAC)"),
                    ("pci_8", "Identificadores únicos por usuario"),
                    ("pci_9", "Seguridad física implementada"),
                    ("pci_10", "Logs de todas las transacciones"),
                    ("pci_11", "Pruebas de penetración periódicas"),
                ],
                "ISO 8583": [
                    ("iso8583_1", "Formato de mensajes ISO 8583 validado"),
                    ("iso8583_2", "Bitmaps correctamente interpretados"),
                    ("iso8583_3", "Encryption y MAC en mensajes"),
                ],
                "ISO 20022": [
                    ("iso20022_1", "Esquemas XML ISO 20022 validados"),
                    ("iso20022_2", "Estructura de mensajes correcta"),
                ],
                "ISO 27001": [
                    ("iso27001_1", "Politicas de seguridad documentadas"),
                    ("iso27001_2", "Gestión de riesgos implementada"),
                    ("iso27001_3", "Control de acceso implementado"),
                    ("iso27001_4", "Criptografía aplicada"),
                    ("iso27001_5", "Seguridad física y ambiental"),
                ],
            }

            user_responses = {}
            for fw in selected_frameworks:
                if fw in requirements:
                    st.markdown(f"### {fw}")
                    for req_id, req_desc in requirements[fw]:
                        user_responses[req_id] = st.checkbox(req_desc, key=req_id)

            submitted = st.form_submit_button("Ejecutar Evaluación")

            if submitted:
                scenario = {
                    "compliance_frameworks": selected_frameworks,
                    **user_responses,
                }

                results = self.agent.analyze_compliance(scenario)

                st.divider()
                st.subheader("📊 Resultados de Cumplimiento")

                col1, col2, col3 = st.columns(3)
                with col1:
                    score_color = (
                        "green"
                        if results["compliance_score"] >= 75
                        else "orange"
                        if results["compliance_score"] >= 50
                        else "red"
                    )
                    st.markdown(
                        f"### Score: <span style='color:{score_color}'>{results['compliance_score']}%</span>",
                        unsafe_allow_html=True,
                    )
                with col2:
                    st.metric("Requisitos Cumplidos", len(results["requirements_met"]))
                with col3:
                    st.metric(
                        "Requisitos Pendientes", len(results["requirements_missing"])
                    )

                if results["risk_assessment"]:
                    for risk in results["risk_assessment"]:
                        risk_color = {
                            "CRITICAL": "🔴",
                            "HIGH": "🟠",
                            "MEDIUM": "🟡",
                            "LOW": "🟢",
                        }.get(risk["level"], "")
                        st.warning(
                            f"**{risk_color} {risk['level']}:** {risk['description']}"
                        )

                if results["requirements_missing"]:
                    st.error("### 📋 Requisitos Pendientes:")
                    for req in results["requirements_missing"]:
                        st.markdown(f"- **{req['name']}**: {req['recommendation']}")

                if results["recommendations"]:
                    st.info("### 💡 Recomendaciones:")
                    for rec in results["recommendations"]:
                        st.markdown(f"- {rec}")

    def render_architecture_wizard(self):
        st.header("🧙‍♂️ Asistente de Arquitectura")

        with st.form("architecture_wizard"):
            st.subheader("Definir Requisitos")

            col1, col2 = st.columns(2)
            with col1:
                wizard_domain = st.selectbox(
                    "Área de Negocio", options=[d.value for d in DomainArea]
                )
                wizard_platform = st.selectbox(
                    "Plataforma Principal", options=[p.value for p in PlatformType]
                )
            with col2:
                wizard_cloud = st.selectbox(
                    "Proveedor Cloud", options=[c.value for c in CloudProvider]
                )
                wizard_complexity = st.select_slider(
                    "Complejidad Esperada",
                    options=["LOW", "MEDIUM", "HIGH"],
                    value="MEDIUM",
                )

            st.subheader("Requisitos de Negocio")
            col3, col4 = st.columns(2)
            with col3:
                req_high_availability = st.checkbox("Alta Disponibilidad (99.99%)")
                req_real_time = st.checkbox("Procesamiento en Tiempo Real")
                req_scale = st.checkbox("Alta Escalabilidad")
            with col4:
                req_compliance = st.multiselect(
                    "Requisitos de Cumplimiento",
                    options=["PCI DSS 4.0", "ISO 27001", "SOX", "GDPR", "BCRA"],
                )

            submitted = st.form_submit_button("Generar Recomendación")

            if submitted:
                platform_enum = PlatformType(wizard_platform)
                cloud_enum = CloudProvider(wizard_cloud)

                requirements = {
                    "high_availability": req_high_availability,
                    "real_time": req_real_time,
                    "scale": req_scale,
                    "compliance": req_compliance,
                }

                recommendation = self.agent.generate_architecture_recommendation(
                    wizard_domain, platform_enum, cloud_enum, requirements
                )

                st.divider()
                st.subheader("📐 Recomendación de Arquitectura")

                col1, col2 = st.columns(2)
                with col1:
                    st.info(
                        f"**Patrón de Arquitectura:**\n\n{recommendation['architecture_pattern']}"
                    )
                with col2:
                    st.info(
                        f"**Proveedor Cloud:** {recommendation['cloud_provider'].upper()}"
                    )

                st.subheader("🛡️ Requisitos de Seguridad")
                sec = recommendation["security_requirements"]
                for key, value in sec.items():
                    st.markdown(f"- **{key}:** {value}")

                st.subheader("📋 Prioridad de Implementación")
                for priority in recommendation["implementation_priority"]:
                    st.markdown(f"- {priority}")

                matching_templates = self.template_manager.search_templates(
                    domain=DomainArea(wizard_domain),
                    platform=platform_enum,
                    cloud=cloud_enum,
                )

                if matching_templates:
                    st.subheader("📄 Templates Recomendados")
                    for t in matching_templates[:5]:
                        with st.expander(f"{t.id}: {t.title}"):
                            st.markdown(f"**Riesgo:** {t.risk_level}")
                            st.markdown(f"**Complejidad:** {t.complexity}")
                            st.markdown(f"**Descripción:** {t.description}")

    def render_template_loader(self):
        st.header("📂 Cargador de Templates")

        col1, col2 = st.columns([1, 2])

        with col1:
            st.subheader("Seleccionar Template")
            template_ids = sorted(
                [t.id for t in self.template_manager.get_all_templates()]
            )
            selected_template_id = st.selectbox("Template ID", template_ids)

            if st.button("Cargar Template"):
                template = self.template_manager.get_template(selected_template_id)
                if template:
                    st.session_state["loaded_template"] = template

        with col2:
            if "loaded_template" in st.session_state:
                t = st.session_state["loaded_template"]
                st.subheader(f"Template: {t.id}")

                col_a, col_b = st.columns(2)
                with col_a:
                    st.markdown(f"**Título:** {t.title}")
                    st.markdown(f"**Dominio:** {t.domain.value}")
                    st.markdown(f"**Riesgo:** {t.risk_level}")
                with col_b:
                    st.markdown(f"**Complejidad:** {t.complexity}")
                    st.markdown(
                        f"**Plataformas:** {', '.join([p.value for p in t.platforms])}"
                    )

                st.markdown("---")
                st.markdown(f"**Descripción:** {t.description}")

                st.markdown("---")
                st.markdown("### Componentes de Arquitectura")
                for comp in t.components:
                    st.markdown(f"- {comp}")

                st.markdown("---")
                st.markdown("### Requisitos de Cumplimiento")
                for comp in t.compliance_requirements:
                    st.markdown(f"- {comp}")

                st.markdown("---")
                st.markdown("### Notas de Implementación")
                st.info(t.implementation_notes)

                if st.button("🗑️ Cerrar Template"):
                    del st.session_state["loaded_template"]
                    st.rerun()

    def render_security_controls_section(self):
        st.header("🛡️ Controles de Seguridad")

        st.markdown("### Controles de Seguridad Bancaria")

        cols = st.columns(3)
        for i, (ctrl_id, ctrl) in enumerate(self.agent.security_controls.items()):
            with cols[i % 3]:
                priority_color = {
                    "CRITICAL": "🔴",
                    "HIGH": "🟠",
                    "MEDIUM": "🟡",
                }.get(ctrl.priority, "⚪")

                with st.expander(
                    f"{priority_color} {ctrl_id}: {ctrl.name}", expanded=False
                ):
                    st.markdown(f"**Descripción:** {ctrl.description}")
                    st.markdown("**Vectores de ataque mitigados:**")
                    for vector in ctrl.mitigation_vectors:
                        st.markdown(f"- {vector.value}")
                    st.markdown(f"**Implementación:** {ctrl.implementation}")
                    st.markdown("**Mapeo Framework:**")
                    for fw, req in ctrl.framework_mapping.items():
                        st.markdown(f"- {fw}: {req}")

    def render_encryption_section(self):
        st.header("🔐 Especificaciones de Cifrado")

        st.markdown("### Algoritmos de Cifrado para Banca")

        for spec_id, spec in self.agent.encryption_specs.items():
            with st.expander(f"🔒 {spec_id}: {spec.algorithm.value}", expanded=False):
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown(f"**Algoritmo:** {spec.algorithm.value}")
                    st.markdown(f"**Longitud de clave:** {spec.key_length} bits")
                    st.markdown(f"**Modo:** {spec.mode}")
                with col2:
                    st.markdown(f"**Generación IV:** {spec.iv_generation}")
                    st.markdown(f"**Rotación:** {spec.rotation_period_days} días")

                st.markdown("**Cumplimiento validado:**")
                for comp in spec.compliance_validated:
                    st.markdown(f"- {comp}")

    def render_threat_models_section(self):
        st.header("🎯 Modelado de Amenazas")

        st.markdown("### Vectores de Ataque y Mitigaciones")

        for threat_id, threat in self.agent.threat_models.items():
            likelihood_color = {
                "HIGH": "🔴",
                "MEDIUM": "🟡",
                "LOW": "🟢",
            }.get(threat.likelihood, "⚪")

            impact_color = {
                "CRITICAL": "🔴",
                "HIGH": "🟠",
                "MEDIUM": "🟡",
                "LOW": "🟢",
            }.get(threat.impact, "⚪")

            with st.expander(f"⚠️ {threat_id}: {threat.name}", expanded=False):
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown(f"**Categoría:** {threat.category.value}")
                    st.markdown(
                        f"**Probabilidad:** {likelihood_color} {threat.likelihood}"
                    )
                with col2:
                    st.markdown(f"**Descripción:** {threat.description}")
                    st.markdown(f"**Impacto:** {impact_color} {threat.impact}")

                st.markdown("---")
                st.markdown("**Controles de mitigación:**")
                for ctrl in threat.mitigation_controls:
                    st.markdown(f"- {ctrl}")

                st.markdown("**Métodos de detección:**")
                for method in threat.detection_methods:
                    st.markdown(f"- {method}")

    def render_security_matrix_summary(self):
        st.header("📊 Matriz de Seguridad")

        matrix = self.agent.get_security_matrix()

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric(
                "Vectores de Ataque", matrix["coverage"]["attack_vectors_covered"]
            )
        with col2:
            st.metric(
                "Controles de Seguridad", matrix["coverage"]["security_controls_count"]
            )
        with col3:
            st.metric(
                "Especificaciones de Cifrado",
                matrix["coverage"]["encryption_specs_count"],
            )
        with col4:
            st.metric("Modelos de Amenazas", matrix["coverage"]["threat_models_count"])

        st.divider()

        col_a, col_b = st.columns(2)

        with col_a:
            st.subheader("Distribución de Controles por Prioridad")
            priority_data = {}
            for ctrl in self.agent.security_controls.values():
                priority_data[ctrl.priority] = priority_data.get(ctrl.priority, 0) + 1
            fig_pie = px.pie(
                values=list(priority_data.values()),
                names=list(priority_data.keys()),
                title="Controles por Prioridad",
                color_discrete_map={
                    "CRITICAL": "red",
                    "HIGH": "orange",
                    "MEDIUM": "yellow",
                },
            )
            st.plotly_chart(fig_pie, use_container_width=True)

        with col_b:
            st.subheader("Distribución de Amenazas por Probabilidad")
            likelihood_data = {}
            for threat in self.agent.threat_models.values():
                likelihood_data[threat.likelihood] = (
                    likelihood_data.get(threat.likelihood, 0) + 1
                )
            fig_bar = px.bar(
                x=list(likelihood_data.keys()),
                y=list(likelihood_data.values()),
                title="Amenazas por Probabilidad",
                color=list(likelihood_data.keys()),
                color_discrete_map={
                    "HIGH": "red",
                    "MEDIUM": "yellow",
                    "LOW": "green",
                },
            )
            st.plotly_chart(fig_bar, use_container_width=True)


def main():
    app = BankingAdvisorApp()

    app.render_header()
    config = app.render_sidebar()

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(
        [
            "🏠 Inicio",
            "🤖 Agentes",
            "🛡️ Seguridad",
            "📋 Templates",
            "✅ Cumplimiento",
            "🧙‍♂️ Asistente",
        ]
    )

    with tab1:
        st.markdown("""
        ## Bienvenido al Banking Architecture Advisor
        
        Este sistema multiagente está diseñado para asistirle en:
        
        - **Diseño de Arquitectura** de soluciones bancarias
        - **Cumplimiento Normativo** PCI DSS 4.0, ISO 27001, SOX, GDPR, BCRA
        - **Seguridad de Cifrado** con especificaciones detalladas
        - **Análisis de Vectores de Ataque** y mitigaciones
        - **Selección de Templates** para diferentes escenarios
        - **Análisis de Riesgo** de implementaciones
        - **Verificación de Requisitos** de cumplimiento
        
        ### Áreas de Especialización:
        - 🏦 Emisión y Procesamiento de Tarjetas (EMV, Tokenización)
        - 💳 Plataformas de Pago (ISO 8583, ISO 20022)
        - 🔐 Seguridad (HSM, PKI, TLS, OAuth, SAML)
        - 📊 Observabilidad (Splunk, Dynatrace, Prometheus, Grafana, ELK)
        - 🗄️ Bases de Datos (Oracle, PostgreSQL, MongoDB, Cassandra)
        - 🔄 Integración (Kafka, RabbitMQ, API Gateways)
        - ☁️ Cloud (AWS, Azure, Google Cloud)
        
        ### Seguridad de Cifrado Implementada:
        - AES-256-GCM para datos en reposo
        - TLS 1.3 con forward secrecy
        - HSM FIPS 140-2 Level 3+
        - RSA-4096 / ECC P-384 para claves asimétricas
        
        Seleccione una opción del menú lateral o las pestañas superiores para comenzar.
        """)

        if config.get("show_compliance"):
            app.render_compliance_matrix()

        if config.get("show_risk"):
            app.render_risk_analysis()

    with tab2:
        app.render_agents_section()

    with tab3:
        st.markdown("## 🛡️ Centro de Seguridad")

        tab_sec1, tab_sec2, tab_sec3, tab_sec4 = st.tabs(
            ["📊 Resumen", "🛡️ Controles", "🔐 Cifrado", "🎯 Amenazas"]
        )

        with tab_sec1:
            app.render_security_matrix_summary()

        with tab_sec2:
            app.render_security_controls_section()

        with tab_sec3:
            app.render_encryption_section()

        with tab_sec4:
            app.render_threat_models_section()

    with tab4:
        app.render_templates_section(config)
        app.render_template_loader()

    with tab5:
        app.render_compliance_checker()

    with tab6:
        app.render_architecture_wizard()


if __name__ == "__main__":
    main()
