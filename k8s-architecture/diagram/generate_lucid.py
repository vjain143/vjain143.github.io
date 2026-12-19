import json
B="https://raw.githubusercontent.com/kubernetes/community/master/icons/png/"
R=B+"resources/labeled/"; C=B+"control_plane_components/labeled/"; I=B+"infrastructure_components/labeled/"
shapes=[];lines=[];n=[0]
def sid(p):
    n[0]+=1; return f"{p}{n[0]}"
def cont(id,x,y,w,h,title,cls=None,dashed=False):
    s={"id":id,"boundingBox":{"x":x,"y":y,"w":w,"h":h}}
    if cls: s.update(type="namedContainer",className=cls,text=title)
    else:
        s.update(type="rectangleContainer",containerTitle={"text":title},
          style={"stroke":{"color":"#7F77DD" if not dashed else "#888780","width":1,"style":"dashed" if dashed else "solid"},"fill":{"type":"color","color":"#FFFFFF00"}})
    shapes.append(s); return id
def icon(id,url,x,y,label=None,sz=70):
    shapes.append({"id":id,"type":"image","boundingBox":{"x":x,"y":y,"w":sz,"h":sz},"image":{"type":"image","url":url},"stroke":{"color":"#00000000","width":0,"style":"solid"}})
    if label:
        shapes.append({"id":id+"_t","type":"text","boundingBox":{"x":x-25,"y":y+sz+2,"w":sz+50,"h":22},"text":f"<p style=\"font-size:11px;text-align:center\">{label}</p>"})
    return id
def aws(id,cls,x,y,label,sz=70):
    shapes.append({"id":id,"type":"namedShape","className":cls,"boundingBox":{"x":x,"y":y,"w":sz,"h":sz}})
    return id
COL={"ctrl":("#5F5E5A","dashed"),"traffic":("#185FA5","solid"),"egress":("#D85A30","solid"),"own":("#534AB7","dashed"),"mount":("#BA7517","dotted")}
def ln(a,b,kind="traffic",label=None,p1=None,p2=None,lt="straight"):
    c,st=COL[kind]
    e1={"type":"shapeEndpoint","style":"none","shapeId":a}; e2={"type":"shapeEndpoint","style":"arrow","shapeId":b}
    if p1: e1["position"]={"x":p1[0],"y":p1[1]}; e2["position"]={"x":p2[0],"y":p2[1]}
    l={"id":sid("l"),"lineType":lt,"endpoint1":e1,"endpoint2":e2,"stroke":{"color":c,"width":2,"style":st}}
    if label: l["text"]=[{"text":f"<span style=\"font-size:10px\">{label}</span>","position":0.5,"side":"top"}]
    lines.append(l)
R2=(1,0.5);L2=(0,0.5);T=(0.5,0);Bt=(0.5,1)
# containers first (z-order)
cont("vpc",260,40,2200,1460,"VPC 10.0.0.0/16","VirtualPrivateCloudVPCAWS2024")
cont("pub",300,100,260,1380,"Public subnets","PublicSubnetAWS2024")
cont("priv",620,100,1800,1380,"Private subnets: EKS cluster","PrivateSubnetAWS2024")
cont("cp",660,140,880,200,"Control plane")
cont("wn",1640,140,700,200,"Worker nodes (x3, 3 AZs)",dashed=True)
cont("ns",860,380,1500,800,"Namespace: shop")
cont("gweb",1040,400,420,140,"web pods",dashed=True)
cont("gapi",1040,580,420,140,"api pods",dashed=True)
cont("gpg",1040,760,420,140,"postgres pods",dashed=True)
# edge, left column
shapes.append({"id":"users","type":"terminator","boundingBox":{"x":20,"y":90,"w":160,"h":56},"text":"<p style=\"font-size:13px;text-align:center\">Internet users</p>"})
aws("r53","ArchAmazonRoute53AWS2024",65,220,"Route 53 DNS")
aws("cf","ArchAmazonCloudFrontAWS2024",65,380,"CloudFront CDN")
aws("waf","ArchAWSWAFAWS2024",65,540,"AWS WAF")
aws("acm","ArchAWSCertificateManagerAWS2024",65,720,"ACM TLS certificate")
aws("s3","ArchAmazonSimpleStorageServiceAWS2024",65,980,"S3 / ECR (VPC endpoint)")
shapes.append({"id":"ext","type":"cloud","boundingBox":{"x":10,"y":1220,"w":180,"h":110},"text":"<p style=\"font-size:12px;text-align:center\">External APIs<br>Stripe, SaaS</p>"})
# public subnet
aws("igw","ResAmazonVPCInternetGatewayAWS2024",395,170,"Internet gateway")
aws("alb","ResElasticLoadBalancingApplicationLoadBalancerAWS2024",395,520,"ALB (HTTPS 443)")
aws("nat","ResAmazonVPCNATGatewayAWS2024",395,1330,"NAT gateway")
# control plane
for i,(f,u,l) in enumerate([("api",C+"api-128.png","kube-apiserver"),("etcd",I+"etcd-128.png","etcd"),("sched",C+"sched-128.png","scheduler"),("cm",C+"c-m-128.png","controller-mgr"),("ccm",C+"c-c-m-128.png","cloud-controller")]):
    icon("cp_"+f,u,700+i*165,190,l)
for i,(f,u,l) in enumerate([("node",I+"node-128.png","node"),("kubelet",C+"kubelet-128.png","kubelet")]):
    icon("wn_"+f,u,1700+i*220,190,l)
# ingress + services
icon("ing",R+"ing-128.png",690,530,"ALB Ingress ctrl")
icon("svcweb",R+"svc-128.png",910,435,"web-svc")
icon("svcapi",R+"svc-128.png",910,615,"api-svc")
icon("svcpg",R+"svc-128.png",910,795,"pg-headless")
for g,y,names in [("web",420,"nginx + envoy proxy + fluent-bit sidecars"),("api",600,"api + envoy proxy + vault-agent sidecars"),("pg",780,"pg-0, pg-1, pg-2 + exporter sidecar")]:
    for i in range(3): icon(f"p_{g}{i}",R+"pod-128.png",1075+i*130,y,None,sz=60)
    shapes.append({"id":f"p_{g}_t","type":"text","boundingBox":{"x":1060,"y":y+65,"w":380,"h":22},"text":f"<p style=\"font-size:11px;text-align:center\">{names}</p>"})
icon("rsweb",R+"rs-128.png",1540,435,"ReplicaSet");icon("depweb",R+"deploy-128.png",1700,435,"Deployment web")
icon("rsapi",R+"rs-128.png",1540,615,"ReplicaSet");icon("depapi",R+"deploy-128.png",1700,615,"Deployment api")
icon("sts",R+"sts-128.png",1540,795,"StatefulSet pg")
icon("hpa",R+"hpa-128.png",1700,795,"HPA (web, api)")
for i in range(3): icon(f"pvc{i}",R+"pvc-128.png",1080+i*130,980,f"data-pg-{i}",sz=55)
for i in range(3): icon(f"pv{i}",R+"pv-128.png",1080+i*130,1230,f"pv-{i}",sz=55)
icon("sc",R+"sc-128.png",1540,1225,"StorageClass gp3")
icon("cron",R+"cronjob-128.png",1890,435,"CronJob backup");icon("jobb",R+"job-128.png",2040,435,"Job");icon("podb",R+"pod-128.png",2190,440,"backup pod",sz=60)
icon("jobm",R+"job-128.png",2040,615,"Job migrate");icon("podm",R+"pod-128.png",2190,620,"migrate pod",sz=60)
icon("kproxy",C+"k-proxy-128.png",685,780,"kube-proxy (every node)",sz=80)
icon("cmap",R+"cm-128.png",1555,990,"ConfigMap app-config",sz=80)
icon("sec",R+"secret-128.png",1735,990,"Secret db-creds",sz=80)
icon("netpol",R+"netpol-128.png",2190,795,"NetworkPolicy egress")
shapes.append({"id":"legend","type":"rectangle","boundingBox":{"x":620,"y":1540,"w":1140,"h":60},"style":{"fill":{"type":"color","color":"#FFFFFF"},"stroke":{"color":"#B4B2A9","width":1,"style":"solid"}},
 "text":"<p style=\"font-size:12px;text-align:left\"><span style=\"color:#185FA5\"><b>Blue solid</b></span> = ingress traffic &nbsp; <span style=\"color:#D85A30\"><b>Orange solid</b></span> = egress traffic &nbsp; <span style=\"color:#534AB7\"><b>Purple dashed</b></span> = owns / creates / binds &nbsp; <span style=\"color:#BA7517\"><b>Amber dotted</b></span> = mounts &nbsp; <span style=\"color:#5F5E5A\"><b>Grey dashed</b></span> = configures</p>"})
shapes.append({"id":"credit","type":"text","boundingBox":{"x":1800,"y":1550,"w":640,"h":40},"text":"<p style=\"font-size:10px;text-align:right\">Kubernetes icons: kubernetes/community, CC BY 4.0. AWS icons: Lucid AWS 2024 library.</p>"})
# lines: ingress
ln("users","r53",p1=Bt,p2=T); ln("r53","cf",p1=Bt,p2=T); ln("cf","waf",p1=Bt,p2=T)
ln("waf","alb",p1=R2,p2=L2); ln("acm","alb","own","TLS cert",p1=R2,p2=(0,0.9))
ln("alb","ing",p1=R2,p2=L2); ln("ing","svcweb",p1=(1,0.3),p2=L2); ln("ing","svcapi",p1=(1,0.7),p2=L2)
ln("svcweb","gweb",p1=R2,p2=(0,0.5)); ln("svcapi","gapi",p1=R2,p2=(0,0.5)); ln("svcpg","gpg",p1=R2,p2=(0,0.5))
# ownership
ln("depweb","rsweb","own",p1=L2,p2=R2); ln("rsweb","gweb","own",p1=L2,p2=(1,0.5))
ln("depapi","rsapi","own",p1=L2,p2=R2); ln("rsapi","gapi","own",p1=L2,p2=(1,0.5))
ln("sts","gpg","own",p1=L2,p2=(1,0.5)); ln("hpa","depapi","own","scales",p1=T,p2=Bt)
ln("cron","jobb","own",p1=R2,p2=L2); ln("jobb","podb","own",p1=R2,p2=L2); ln("jobm","podm","own",p1=R2,p2=L2)
for i in range(3):
    ln(f"p_pg{i}",f"pvc{i}","mount",p1=Bt,p2=T); ln(f"pvc{i}",f"pv{i}","own",p1=Bt,p2=T)
ln("sc","pv2","own","provisions",p1=L2,p2=R2)
ln("kproxy","svcpg","ctrl","programs",p1=R2,p2=L2)
ln("gapi","cmap","mount","mounts",p1=(0.95,1),p2=T)
ln("gpg","sec","mount","mounts",p1=(1,0.9),p2=T)
# egress
ln("netpol","nat","egress","egress allowed",p1=Bt,p2=R2,lt="elbow")
ln("nat","ext","egress",p1=L2,p2=R2); ln("nat","s3","egress","VPC endpoint",p1=T,p2=R2,lt="elbow")
doc={"version":1,"pages":[{"id":"page1","title":"Kubernetes on EKS","shapes":shapes,"lines":lines}]}
open("doc.json","w").write(json.dumps(doc))
print(len(shapes),len(lines),len(json.dumps(doc)))
