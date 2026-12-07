---
title: "Tatlong Terraform mirror, iisang file ng AWS provider"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [aws, terraform, storage]
summary: "Gumamit ng 985.77 MiB sa disk ang magkakahiwalay na mirror ng tatlong proyekto. Sa hard link, nanatiling hiwalay ang mga path at naging 328.64 MiB ang gamit."
image: architecture.png
image_alt: "Mga VPC sa Seoul at Tokyo sa loob ng AWS at ang Terraform runner at provider volume sa labas nito."
draft: false
---

Pinamamahalaan ng PODBAG ang bawat file sa mga container image. Kapag may magkaparehong file sa ilang image, maaaring magtago ang image store ng iisang kopya. Nais naming malaman kung magagamit din ang ideyang ito sa pagpapatakbo ng Terraform.

Maaaring pareho ang AWS provider binary ng isang proyekto sa Seoul at isa sa Tokyo kung pareho ang platform ng runner at bersiyon ng provider. Paano kung may sariling mirror path ang bawat proyekto pero iisang file ang tinutukoy ng mga path? Inaasahan naming makakatipid sa disk at magagamit muli ng operating system ang mga pahina ng file na nasa RAM na. Sinukat namin nang hiwalay sa tatlong proyekto ang espasyo sa disk, ang mga pahina ng file sa RAM at ang memory na ginamit ng mga proseso ng Terraform.

## Saan nakaimbak ang mga file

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
