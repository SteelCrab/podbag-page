---
title: "Tatlong Terraform mirror, iisang file ng AWS provider"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [aws, terraform, storage]
summary: "Nag-deploy ng Fargate ang tatlong proyekto sa Seoul at Tokyo. Nakatipid ng 657.11 MiB sa disk ang mga hard link sa provider mirrors. Sinukat din ang parehong setup sa Docker."
image: architecture.png
image_alt: "Mga VPC sa Seoul at Tokyo sa loob ng AWS at ang Terraform runner at provider volume sa labas nito."
draft: false
---

Pinamamahalaan ng PODBAG ang bawat file sa mga container image. Kapag may magkaparehong file sa ilang image, maaaring magtago ang image store ng iisang kopya. Nais naming malaman kung magagamit din ang ideyang ito sa pagpapatakbo ng Terraform.

Maaaring pareho ang AWS provider binary ng isang proyekto sa Seoul at isa sa Tokyo kung pareho ang platform ng runner at bersiyon ng provider. Paano kung may sariling mirror path ang bawat proyekto pero iisang file ang tinutukoy ng mga path? Inaasahan naming makakatipid sa disk at magagamit muli ng operating system ang mga pahina ng file na nasa RAM na. Sinukat namin nang hiwalay sa tatlong proyekto ang espasyo sa disk, ang mga pahina ng file sa RAM at ang memory na ginamit ng mga proseso ng Terraform.

## Pagsukat gamit ang pribadong serbisyo ng Fargate {#fargate}

May sariling VPC sa dalawang Availability Zone ang bawat proyekto. Tinatanggap ng pampublikong ALB ang /32 address ng test client. Kinukuha ng dalawang pribadong task ang parehong image digest mula sa regional ECR. Gumagamit ang ECR at Logs ng interface endpoints at ang mga image layer ng S3 gateway endpoint.

![Pagsukat gamit ang pribadong serbisyo ng Fargate](fargate.svg)

| Paraan | Disk · MiB | File cache · MiB | RSS ng plan o query · MiB | Handa ang HTTP · s | Pagtanggal · s |
| --- | ---: | ---: | ---: | ---: | ---: |
| AWS CLI | — | — | {{n:87.59}} | {{n:54.79}} | {{n:240.04}} |
| Terraform CLI | {{n:1166.39}} | {{n:100.75}} | {{n:440.98}} | {{n:54.98}} | {{n:233.56}} |
| Docker | {{n:985.77}} | {{n:985.69}} | {{n:446.57}} | {{n:54.96}} | {{n:243.59}} |
| PODBAG | {{n:985.76}} | {{n:985.69}} | {{n:442.62}} | {{n:60.80}} | {{n:233.49}} |
| PODBAG + links | {{n:328.65}} | {{n:328.56}} | {{n:463.48}} | {{n:60.41}} | {{n:234.04}} |

Kabuuan ng tatlong mirror ang disk at file cache. Median ng isang takbo kada proyekto ang ibang column. Direktang tumatawag ang AWS CLI sa ECS. Ginagamit ng Terraform ang kasalukuyang state ng imprastraktura. May laman na ang cache ng macOS.

Nakatipid ang hard links ng {{n:657.11}} MiB ({{n:66.66}}%) sa disk at {{n:657.12}} MiB sa resident file pages kumpara sa karaniwang PODBAG. Sa tatlong offline init sa Docker volume na may parehong hard links, {{n:328.64}} MiB ang disk at {{n:328.56}} MiB ang cache.

Pumasa ang lahat ng 15 deployment sa HTTP 200 check ng ALB at sa pagsusuri ng tugon sa bawat task. Bawat isa ay may dalawang healthy target at parehong tama ang digest ng mga task. Ang reservation ay 512 MiB kada task. Ang RSS ng app ay {{n:0.39}}–{{n:0.43}} MiB.

Nananatili ang network at ALB sa pagitan ng mga takbo. Pagkatapos ng paglilinis, zero ang natirang test resources sa mga kategoryang sinuri sa dalawang rehiyon. Sa audit, 6 lumang task definition revision ang nasa DELETE_IN_PROGRESS.

[Imprastraktura](https://github.com/SteelCrab/podbag/blob/46fc4dd0aa3e7fb6efc0bc930eb78ca03c0e9d4a/dev/bench/terraform-fargate/README.md) · [Mga sukat](https://github.com/SteelCrab/podbag/blob/46fc4dd0aa3e7fb6efc0bc930eb78ca03c0e9d4a/dev/bench/terraform-fargate/measurements.json) · [AWS ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/vpc-endpoints.html) · [ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/delete-task-definition-v2.html)

## Unang pagsubok gamit ang VPC at security group

May sariling Terraform root ang development sa Seoul, production sa Seoul at production sa Tokyo. Bawat root ay gumagawa ng isang VPC at isang security group na walang inbound o outbound rule. Iisang opisyal na Terraform image ang gamit sa labas ng AWS. Bineberipika ng publisher ang package gamit ang lock file, kinukuha ang hash ng bawat file at gumagawa ng hard link sa mga mirror. Read-only ang mount ng mga proyekto.

![Mga VPC sa Seoul at Tokyo sa loob ng AWS at ang Terraform runner at provider volume sa labas nito.](architecture.svg)

## Disk, file cache at memory ng proseso

Sa Apple M5, may tig-5 vCPU at 6 GiB ang Linux ARM64 VM ng Docker at PODBAG. Ginamit ang Terraform 1.10.0 at AWS provider 5.0.0. Inalis sa cache ang mga test file lamang. Sunod-sunod na in-initialize ang tatlong root at binilang ang mga resident page ayon sa inode. Sa mga kopya, lumaki ang cache mula 328.56 hanggang 657.12 at 985.69 MiB. Sa mga link, nanatili ito sa 328.56 MiB.

| Mga mirror sa Linux | Disk · MiB | File cache · MiB | Peak plan RSS · MiB |
| --- | ---: | ---: | ---: |
| Docker | {{n:985.77}} | {{n:985.69}} | {{n:401.11}} |
| PODBAG | {{n:985.77}} | {{n:985.69}} | {{n:434.85}} |
| PODBAG · hard links | {{n:328.64}} | {{n:328.56}} | {{n:432.81}} |

Ang RSS ay median ng naobserbahang pinakamataas na gamit ng tatlong process tree. Maaaring mag-overlap ang RSS at cache. Gumamit pa rin ng halos 433 MiB ang plan na may mga link. Kung hindi kailangan ng hiwalay na path, isang shared mirror ang sapat. Maaari ring gumamit ng hard link sa Docker volume sa angkop na filesystem.

Sa macOS, 1,166.39 MiB ang tatlong Terraform mirror at 399.97 MiB ang median ng peak RSS ng plan. Nasa cache na ang mga file pagkatapos kopyahin. Walang Terraform provider ang AWS CLI. Umabot sa 199.64 MiB ang instalasyon. Pagkatapos ng mga read-only na VPC query, 31.94 MiB ng mga file ang resident at 127.48 MiB ang median ng peak RSS ng mga query.

## Paglikha at pagtanggal sa AWS

Bawat paraan ay gumawa at nagtanggal ng isang VPC at isang security group sa bawat root. Pinagsama ang tatlong run, isa bawat root. Kasama sa Terraform ang init, plan, apply at destroy. Direktang create at delete command ang sinukat sa AWS CLI. Hiwalay ang pag-download at pagsusuri pagkatapos ng bawat run.

| Paraan | Paglikha · s | Pagtanggal · s | Kabuuan · s |
| --- | ---: | ---: | ---: |
| AWS CLI | {{n:10.23}} | {{n:5.73}} | {{n:15.96}} |
| Terraform CLI | {{n:13.46}} | {{n:13.94}} | {{n:39.24}} |
| Docker | {{n:13.20}} | {{n:13.34}} | {{n:32.20}} |
| PODBAG | {{n:12.75}} | {{n:12.62}} | {{n:29.76}} |
| PODBAG · hard links | {{n:14.05}} | {{n:13.65}} | {{n:32.41}} |

Natanggal ang lahat ng 15 VPC at 15 application security group. Wala ring natirang route table, network ACL, security group o network interface para sa mga VPC na iyon sa dalawang rehiyon.

## Patakbuhin ang halimbawa

Magsimula sa offline test. Para sa team deployment, may sariling S3 state key ang bawat root at gumagamit ng native lock, KMS encryption, pagsusuri ng account at pansamantalang role credentials. Local state ang ginamit sa aktuwal na pagsukat, kaya hindi kasama ang oras ng S3 backend.

```sh
cd dev/bench/terraform-aws
export TF_MIRROR_VOLUME=tf-aws-example
./prepare.sh "$TF_MIRROR_VOLUME"
podbag run --rm --network none -v "$PWD:/lab:ro" -v "$TF_MIRROR_VOLUME:/store:ro" \
  --entrypoint /bin/sh docker.io/hashicorp/terraform:1.10.0 /lab/tests/offline.sh
```

[Halimbawa at gabay](https://github.com/SteelCrab/podbag/tree/224a143299256bd42378c750e1054140868bcdb3/dev/bench/terraform-aws) · [Orihinal na datos](https://github.com/SteelCrab/podbag/blob/224a143299256bd42378c750e1054140868bcdb3/dev/bench/terraform-aws/measurements.json) · [Gabay sa seguridad ng AWS](https://docs.aws.amazon.com/prescriptive-guidance/latest/terraform-aws-provider-best-practices/security.html) · [Mga icon ng AWS](https://aws.amazon.com/architecture/icons/)
