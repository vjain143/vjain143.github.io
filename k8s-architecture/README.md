# Kubernetes on EKS: ingress to egress

![Architecture](diagram/k8s-eks-architecture.png)

End-to-end reference architecture for a Kubernetes workload on AWS EKS.

**Ingress:** Users → Route 53 → CloudFront → WAF → ALB (TLS via ACM) → Ingress → Services → Pods
**Egress:** Pods → NetworkPolicy (default deny, allowlist) → NAT gateway → external APIs, or VPC endpoints → S3 / ECR

## What's in the cluster

| Kind | Objects |
|---|---|
| Deployment → ReplicaSet | `web` (x3), `api` (x3) |
| StatefulSet | `pg` (pg-0..2), each with its own PVC → PV (StorageClass `gp3`, EBS CSI) |
| Job / CronJob | `migrate` Job, `backup` CronJob → Job → pod |
| Sidecars | envoy proxy, fluent-bit, vault-agent, postgres exporter |
| Config | ConfigMap `app-config`, Secret `db-creds`, ServiceAccount (IRSA) |
| Networking | Services (ClusterIP, headless), kube-proxy, Ingress (AWS LB Controller), NetworkPolicy |
| Scaling | HPA on web and api |

## Legend

- Blue solid: ingress traffic
- Orange solid: egress traffic
- Purple dashed: owns / creates / binds
- Amber dotted: mounts
- Grey dashed: configures

## Regenerating the diagram

`diagram/generate_lucid.py` writes `doc.json` in Lucid Standard Import format. Import it into Lucidchart to edit.

Kubernetes icons: [kubernetes/community](https://github.com/kubernetes/community/tree/master/icons), CC BY 4.0. AWS icons: Lucid AWS 2024 shape library.
