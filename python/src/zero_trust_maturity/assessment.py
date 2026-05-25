"""
CISA Zero Trust Maturity Model — Assessment Items & Lookup Tables

22 assessment items mapped to the 5 CISA pillars:
  Identity, Devices, Networks, Applications & Workloads, Data

Each item includes scoring criteria for maturity levels 1-4:
  1 = Traditional, 2 = Initial, 3 = Advanced, 4 = Optimal

Reference: CISA Zero Trust Maturity Model v2.0 (2023)
"""

PILLARS = [
    "Identity",
    "Devices",
    "Networks",
    "Applications & Workloads",
    "Data",
]

# ──────────────────────────────────────────────
# 22 Assessment Items grouped by pillar
# ──────────────────────────────────────────────

ASSESSMENT_ITEMS = {
    "Identity": [
        {
            "id": "ID-1",
            "title": "Identity Authentication",
            "description": "How are users authenticated before accessing resources?",
            "criteria": {
                1: "Passwords only; single-factor authentication for most users",
                2: "MFA deployed for privileged accounts; SSO partially adopted",
                3: "Phishing-resistant MFA for all users; centralized identity provider",
                4: "Continuous, risk-based authentication with passwordless methods enterprise-wide",
            },
        },
        {
            "id": "ID-2",
            "title": "Identity Stores & Integration",
            "description": "How are identity stores managed and integrated?",
            "criteria": {
                1: "Multiple siloed directories with manual provisioning",
                2: "Primary directory consolidated; some automated provisioning",
                3: "Unified identity platform with automated lifecycle management",
                4: "Federated identity across all environments with real-time synchronization",
            },
        },
        {
            "id": "ID-3",
            "title": "Risk Assessment for Access",
            "description": "How is risk assessed when granting access?",
            "criteria": {
                1: "Static role-based access with infrequent reviews",
                2: "Periodic access reviews; some risk-based policies",
                3: "Real-time risk scoring influences access decisions dynamically",
                4: "Continuous adaptive access with ML-driven anomaly detection",
            },
        },
        {
            "id": "ID-4",
            "title": "Privileged Access Management",
            "description": "How is privileged access controlled and monitored?",
            "criteria": {
                1: "Shared admin accounts; minimal logging of privileged actions",
                2: "PAM tool deployed; privileged sessions partially recorded",
                3: "Just-in-time privileged access; full session recording and alerting",
                4: "Zero standing privileges; all elevated access is ephemeral and fully audited",
            },
        },
        {
            "id": "ID-5",
            "title": "Visibility & Analytics — Identity",
            "description": "What visibility do you have into identity-related events?",
            "criteria": {
                1: "Basic login/logout logs; no centralized analysis",
                2: "Identity logs aggregated in SIEM; basic alerting rules",
                3: "Behavioral analytics on identity events; automated incident correlation",
                4: "Comprehensive identity threat detection with automated response playbooks",
            },
        },
    ],
    "Devices": [
        {
            "id": "DV-1",
            "title": "Device Inventory & Compliance",
            "description": "How are devices inventoried and checked for compliance?",
            "criteria": {
                1: "Incomplete asset inventory; no compliance checks before access",
                2: "Asset inventory exists; compliance checked periodically",
                3: "Real-time asset inventory with continuous compliance monitoring",
                4: "Automated, comprehensive inventory with compliance enforcement at access time",
            },
        },
        {
            "id": "DV-2",
            "title": "Device Threat Protection",
            "description": "How are devices protected against threats?",
            "criteria": {
                1: "Traditional antivirus only; signature-based detection",
                2: "EDR deployed on managed devices; basic threat prevention",
                3: "EDR/XDR with behavioral detection across all managed endpoints",
                4: "Integrated endpoint protection with automated response and threat hunting",
            },
        },
        {
            "id": "DV-3",
            "title": "Device Trust Assessment",
            "description": "How is device health evaluated before granting access?",
            "criteria": {
                1: "No device health check; any device can connect",
                2: "Basic device posture checks (OS version, AV status) for some resources",
                3: "Comprehensive device trust scoring before access; managed and unmanaged devices differentiated",
                4: "Continuous device trust assessment with real-time posture signals feeding access decisions",
            },
        },
        {
            "id": "DV-4",
            "title": "Visibility & Analytics — Devices",
            "description": "What visibility do you have into device security posture?",
            "criteria": {
                1: "Minimal device telemetry; no centralized view",
                2: "Device health dashboards for managed endpoints",
                3: "Unified device analytics across managed and unmanaged endpoints",
                4: "Real-time device risk scoring with predictive analytics and automated remediation",
            },
        },
    ],
    "Networks": [
        {
            "id": "NW-1",
            "title": "Network Segmentation",
            "description": "How is the network segmented to limit lateral movement?",
            "criteria": {
                1: "Flat network; minimal segmentation beyond DMZ",
                2: "VLANs and basic segmentation for sensitive zones",
                3: "Micro-segmentation with software-defined perimeters for critical workloads",
                4: "Full micro-segmentation with identity-aware, application-level network policies",
            },
        },
        {
            "id": "NW-2",
            "title": "Traffic Encryption",
            "description": "How is network traffic encrypted?",
            "criteria": {
                1: "Encryption only at the perimeter (VPN); internal traffic largely unencrypted",
                2: "TLS for external-facing services; some internal encryption",
                3: "Encryption for all traffic in transit including east-west; certificate management automated",
                4: "Mutual TLS everywhere; cryptographic identity for all workloads; automated key rotation",
            },
        },
        {
            "id": "NW-3",
            "title": "Network Monitoring & Threat Detection",
            "description": "How is network traffic monitored for threats?",
            "criteria": {
                1: "Perimeter firewall logs only; no internal traffic monitoring",
                2: "IDS/IPS at network boundaries; basic flow analysis",
                3: "Full network traffic analysis including east-west; behavioral anomaly detection",
                4: "AI-driven network detection and response with automated containment",
            },
        },
        {
            "id": "NW-4",
            "title": "DNS & Internet Security",
            "description": "How is DNS traffic and internet access secured?",
            "criteria": {
                1: "No DNS filtering; unrestricted internet access",
                2: "DNS filtering for known malicious domains; basic web proxy",
                3: "Protective DNS with threat intelligence; SWG with TLS inspection",
                4: "Encrypted DNS (DoH/DoT) with real-time threat feeds; full SWG with CASB integration",
            },
        },
        {
            "id": "NW-5",
            "title": "Visibility & Analytics — Networks",
            "description": "What visibility do you have into network activity?",
            "criteria": {
                1: "Basic perimeter logs; no centralized network visibility",
                2: "NetFlow/IPFIX collection; dashboards for key network segments",
                3: "Full packet capture capability; correlated network analytics",
                4: "Comprehensive network observability with real-time topology mapping and automated response",
            },
        },
    ],
    "Applications & Workloads": [
        {
            "id": "AW-1",
            "title": "Application Access Control",
            "description": "How is access to applications controlled?",
            "criteria": {
                1: "VPN-based access; applications trust the network",
                2: "Some applications behind identity-aware proxy; partial SSO",
                3: "All applications accessed through identity-aware proxy with per-request authorization",
                4: "Continuous authorization for every application session with context-aware policies",
            },
        },
        {
            "id": "AW-2",
            "title": "Application Security Testing",
            "description": "How are applications tested for security vulnerabilities?",
            "criteria": {
                1: "Ad-hoc or no security testing; reliance on perimeter defenses",
                2: "Periodic SAST/DAST scans; manual penetration testing annually",
                3: "Automated SAST/DAST/SCA integrated into CI/CD; frequent pen testing",
                4: "Continuous security testing with runtime protection (RASP); automated remediation in pipeline",
            },
        },
        {
            "id": "AW-3",
            "title": "Workload Security & Isolation",
            "description": "How are workloads secured and isolated?",
            "criteria": {
                1: "Monolithic deployments; shared infrastructure with minimal isolation",
                2: "Some containerization; basic workload isolation in cloud environments",
                3: "Container orchestration with security policies; workload identity for service-to-service auth",
                4: "Immutable infrastructure with cryptographic workload identity; runtime protection and sandboxing",
            },
        },
        {
            "id": "AW-4",
            "title": "Visibility & Analytics — Applications",
            "description": "What visibility do you have into application behavior?",
            "criteria": {
                1: "Minimal application logging; no centralized monitoring",
                2: "Application logs sent to SIEM; basic error and access alerting",
                3: "Distributed tracing and APM across services; correlated with security events",
                4: "Full observability stack with anomaly detection, automated incident response, and chaos testing",
            },
        },
    ],
    "Data": [
        {
            "id": "DA-1",
            "title": "Data Inventory & Classification",
            "description": "How is data inventoried and classified?",
            "criteria": {
                1: "No formal data inventory; classification is ad hoc or absent",
                2: "Partial data inventory; classification policy exists but inconsistently applied",
                3: "Comprehensive data inventory with automated classification and labeling",
                4: "Real-time data discovery and classification with automated policy enforcement",
            },
        },
        {
            "id": "DA-2",
            "title": "Data Encryption",
            "description": "How is data encrypted at rest and in use?",
            "criteria": {
                1: "Encryption at rest for some databases; no encryption of data in use",
                2: "Encryption at rest for all primary datastores; key management partially centralized",
                3: "Encryption at rest and in transit everywhere; centralized KMS with automated rotation",
                4: "Encryption at rest, in transit, and in use (confidential computing); hardware-backed key management",
            },
        },
        {
            "id": "DA-3",
            "title": "Data Loss Prevention",
            "description": "How is data exfiltration prevented?",
            "criteria": {
                1: "No DLP controls; reliance on perimeter to prevent data loss",
                2: "Basic DLP rules for email and web uploads; limited coverage",
                3: "Comprehensive DLP across endpoints, cloud, and network; content inspection",
                4: "Context-aware DLP with user behavior analytics; automated response to exfiltration attempts",
            },
        },
        {
            "id": "DA-4",
            "title": "Data Access Governance",
            "description": "How is access to sensitive data governed?",
            "criteria": {
                1: "Broad access permissions; no data-level access reviews",
                2: "Some data access policies; periodic reviews for regulated data",
                3: "Granular, attribute-based access controls on data; automated access certification",
                4: "Dynamic data access based on real-time context; continuous monitoring with automated revocation",
            },
        },
    ],
}


# ──────────────────────────────────────────────
# Pillar dependency graph
# ──────────────────────────────────────────────
# Key = pillar, Value = dict with:
#   "prerequisites":   pillars that should be addressed first
#   "co_dependencies": pillars that benefit from parallel improvement
#   "enables":         pillars that this one unlocks or strengthens

PILLAR_DEPENDENCIES = {
    "Identity": {
        "prerequisites": [],
        "co_dependencies": ["Devices"],
        "enables": ["Networks", "Applications & Workloads", "Data"],
        "rationale": (
            "Identity is the foundation of zero trust. Strong identity controls "
            "are a prerequisite for enforcing policies in every other pillar."
        ),
    },
    "Devices": {
        "prerequisites": ["Identity"],
        "co_dependencies": ["Identity"],
        "enables": ["Networks", "Applications & Workloads"],
        "rationale": (
            "Device trust assessment depends on knowing who owns the device (Identity). "
            "Device posture signals feed into network and application access decisions."
        ),
    },
    "Networks": {
        "prerequisites": ["Identity", "Devices"],
        "co_dependencies": ["Applications & Workloads"],
        "enables": ["Data"],
        "rationale": (
            "Micro-segmentation and identity-aware networking require mature Identity "
            "and Devices pillars. Network controls protect data flows directly."
        ),
    },
    "Applications & Workloads": {
        "prerequisites": ["Identity"],
        "co_dependencies": ["Networks", "Devices"],
        "enables": ["Data"],
        "rationale": (
            "Application-level zero trust requires identity-aware proxies and device trust. "
            "Application security testing protects the workloads that process data."
        ),
    },
    "Data": {
        "prerequisites": ["Identity", "Applications & Workloads"],
        "co_dependencies": ["Networks"],
        "enables": [],
        "rationale": (
            "Data protection is the ultimate objective of zero trust. Effective data controls "
            "depend on mature identity, application, and network capabilities."
        ),
    },
}


# ──────────────────────────────────────────────
# Implementation effort benchmarks
# ──────────────────────────────────────────────
# Maps (from_level, to_level) to effort classification and typical timeline.

EFFORT_BENCHMARKS = {
    (1, 2): {
        "effort": "quick-win",
        "timeline": "1-3 months",
        "description": "Foundation-setting changes achievable with existing tools and policy updates",
    },
    (2, 3): {
        "effort": "medium",
        "timeline": "3-9 months",
        "description": "Requires new tooling, process redesign, and cross-team coordination",
    },
    (3, 4): {
        "effort": "strategic",
        "timeline": "9-18 months",
        "description": "Advanced capabilities requiring significant investment, automation, and cultural change",
    },
    (1, 3): {
        "effort": "medium",
        "timeline": "6-12 months",
        "description": "Two-level jump requiring phased approach with tooling and process investment",
    },
    (1, 4): {
        "effort": "strategic",
        "timeline": "12-24 months",
        "description": "Full transformation from traditional to optimal; needs executive sponsorship and phased roadmap",
    },
    (2, 4): {
        "effort": "strategic",
        "timeline": "9-18 months",
        "description": "Major capability uplift requiring advanced tooling, automation, and organizational maturity",
    },
}


# ──────────────────────────────────────────────
# Pillar-specific improvement recommendations
# ──────────────────────────────────────────────

IMPROVEMENT_ACTIONS = {
    "Identity": {
        2: [
            "Deploy MFA for all privileged accounts and critical applications",
            "Consolidate identity stores into a primary directory (e.g., Azure AD / Entra ID, Okta)",
            "Implement basic access review process for sensitive roles",
        ],
        3: [
            "Roll out phishing-resistant MFA (FIDO2/WebAuthn) enterprise-wide",
            "Implement just-in-time privileged access management",
            "Deploy identity threat detection and response (ITDR) capabilities",
        ],
        4: [
            "Adopt passwordless authentication as the default",
            "Implement continuous adaptive access with ML-driven risk scoring",
            "Achieve zero standing privileges across all environments",
        ],
    },
    "Devices": {
        2: [
            "Complete asset inventory for all managed endpoints",
            "Deploy EDR on all managed devices",
            "Implement basic device compliance checks before granting access",
        ],
        3: [
            "Extend EDR/XDR coverage to all endpoints including mobile",
            "Implement comprehensive device trust scoring",
            "Differentiate access policies for managed vs. unmanaged devices",
        ],
        4: [
            "Deploy real-time device risk scoring with predictive analytics",
            "Automate device remediation and quarantine workflows",
            "Integrate device telemetry into unified security operations platform",
        ],
    },
    "Networks": {
        2: [
            "Implement VLAN segmentation for sensitive network zones",
            "Deploy TLS for all external-facing services",
            "Set up DNS filtering for known malicious domains",
        ],
        3: [
            "Deploy micro-segmentation for critical workloads",
            "Encrypt all east-west traffic with automated certificate management",
            "Implement full network traffic analysis with behavioral detection",
        ],
        4: [
            "Achieve identity-aware, application-level micro-segmentation everywhere",
            "Deploy mutual TLS with cryptographic identity for all workloads",
            "Implement AI-driven network detection and response with automated containment",
        ],
    },
    "Applications & Workloads": {
        2: [
            "Deploy identity-aware proxy for critical applications",
            "Integrate SAST/DAST scanning into CI/CD pipelines",
            "Containerize key workloads with basic isolation",
        ],
        3: [
            "Route all application access through identity-aware proxy with per-request auth",
            "Implement continuous security testing with SCA in pipelines",
            "Deploy workload identity for service-to-service authentication",
        ],
        4: [
            "Implement continuous authorization for every application session",
            "Deploy runtime application self-protection (RASP)",
            "Adopt immutable infrastructure with cryptographic workload identity",
        ],
    },
    "Data": {
        2: [
            "Create data inventory and classification policy",
            "Encrypt all primary data stores at rest",
            "Implement basic DLP rules for email and web uploads",
        ],
        3: [
            "Deploy automated data discovery and classification",
            "Implement centralized key management with automated rotation",
            "Roll out comprehensive DLP across endpoints, cloud, and network",
        ],
        4: [
            "Adopt confidential computing for sensitive workloads",
            "Implement context-aware DLP with user behavior analytics",
            "Deploy dynamic, real-time data access controls with continuous monitoring",
        ],
    },
}
