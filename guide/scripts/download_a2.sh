#!/usr/bin/env bash
set -euo pipefail
RAW=/Users/sev/Projects/experiments/korean-learning/guide/audio/raw
dl() { curl -sSL --fail "$2" -o "$RAW/${1}.mp3" & }

dl grammar_ko_1 "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/eYLMJmlgeohZgyedP7xX/f6NQS5xa16Ne1XPHCKoj/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=yf4QiZZB2l7ZV43SKTFiK6H3mrw="
dl grammar_ko_2 "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/kLsUKc20Gq8l68Ho9971/m8RwcrVmdO5xY8jD9fUa/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=DOhiZCFZquFeiEew-b0659H6WdI="
dl l13_ko_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/saSXOknZjay77owbR8R2/BekGP0GZrKpYMakfs0Wx/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=HpwqBNwvf3epMCk1Kghie8HWcHc="
dl l13_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/voUtPyeSlkpc7Uy4XsT0/vPn0V46lfmUvLSuYomZJ/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=b1QU_Urq1NVFNYa1ox_MLJzzT0A="
dl l13_ru_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/pnZXWGIFfwYhxuEL6qk4/HapsX7DDf8IFypjgzLJO/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=oMEnsxuj4RwAMnv2IJL1z4_VGsQ="
dl l14_ko_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/ddkUnm1ny9XOGaimeLKs/aCxRHnd9E1js1Jb7KF01/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=CNBwTlLiYkCplggJSlLYw0Nsyog="
dl l14_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/0DRqGKyVghCdhZeDpcDM/N9ztybDCteIZ22MoIPFe/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=h_4v81Y3hvXuqrQQT6SlCmM9NIQ="
dl l14_ru_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/jWWznCCI7Yjy02LJ8kCL/37pJ1WuEBFwyLvuH2Dq3/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=G7AqRt-FvSFUSHEP3hAseYMja6A="
wait

dl l15_ko_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/AUyjHDVK8klI2jsHgJPw/5GkrVY5zY4dURNQHPDDa/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=e-wlOjMRjO_QaVzNdlKtOO88BX0="
dl l15_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/hzuspekcx5j20duhLRBZ/dTmDZnpPXBq3nehArvBM/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=WjpkiQ05CPSLgelXXMcleUQtvt8="
dl l15_ru_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/5daYOAYItITKMEQ5DtQL/OlUI1Idj9UV6M7cvK4sQ/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=opObwocFOjDej3znI92cXVu5Xic="
dl l16_ko_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/IEAQgTtawi0DRTWjzeUh/zPA3Vn1lWrZqFIoUyFDw/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=9GeQUhokrrFmpgs1wbp2DM1FkZI="
dl l16_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/R8BDzczuBhfguJmdg6mM/1FQz5NQCW6d0WaZlxP71/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=wtDDeGKcAQZUdbD0qDSW5hNfJ4c="
dl l16_ru_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/KSz85jD4tnScso2iSPis/dUkReHz7UaiCPLvrt68I/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=-pQud1HeIzZhWGyFTk4h3I4hjgU="
dl l17_ko_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/grbJiCoiykK9PNVSquHt/ci4EZ1Y9rsir3dGYyxIA/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=MlAJXv0_VCxbHJJoqN7kxiOqfXk="
dl l17_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/Z9VbOp9tNcplprbrjUJN/aeNVquOCBKC2XIpkHh60/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=LzrIUgwSsdhQ_tEHwAC4lrX2f7c="
wait

dl l17_ru_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/291HW6PQoRLZH3zrFgAb/bsjs5PZHNUh0M7NvesNV/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=gkgbOM1M0p9bXEPcn98PW2gBVrE="
dl l18_ko_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/JGRmcFlHud10zAOgsOJQ/NDPMQPKifUK9x93USNqd/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=nirSPcezMpaA9gBj-xICVgXXYWQ="
dl l18_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/IH6GkfgH8NBQUJUALLmr/HmVnsMIR19r83XHPBq90/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=da-N-F3GFmfdyYZkgrMxC6PjR18="
dl l18_ru_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/u50X04qQqF7dWHjC2aMs/mn8Y1ts9ZE6zGdwEcrBw/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=kKsJfB3YHG1JGh4X3Qt6e9qNuFY="
dl l19_ko_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/ylaGTMeZCurCw4IgqpV2/6SK38DwJGODpREedNO4U/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=pEoa8sE9423snT-91C4wDkkDEMQ="
dl l19_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/zl6Q2vpxRAFbz2dTYTml/ova1fP5mdFoTi2eAs6Hw/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=6WQ7xgzo007i3u5cfut3RSAjsEM="
dl l19_ru_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/Bz0zp18OWJ8xqNlqbICT/KBK2BSkPyHuKP7dexZ0W/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=qL65jRo_0GerUlAznzI4xZDZw6U="
dl l20_ko_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/8AIbwzqnv1EMW96V42XV/6vMyG1U9ZFKMZ22vDbxD/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=Z4LInCOq26nlnJJmHjLO-4Q8RPw="
wait

dl l20_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/gzm3RO5GDkNs0mUR8XJY/hpCtCpm5vmvp1ApzMCoM/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=Q2IKhgm3gHMmNBGODekMBxDZfZg="
dl l20_ru_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/NljCu3wwzg3uEIlGOj3U/vLKEnZMGoDplaHHY69tK/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=bM4cuwABYY4YKvq7MLIWv26d21Q="
dl l21_ko_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/L1zYCrhCm59R3xoIjvxg/U0wYxLsJ3YcydzFAC3d5/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=srvPuAfQuPXsGLJDkPhPKNoLeqc="
dl l21_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/kNXLeGYfho8gYfC7ZxKG/rTJMgrtFR9oDyx1wGtio/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=_9Wz3iDaN27P_VZOYI5BG9B5-rg="
dl l21_ru_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/7fe9FfTkwy76IXno8JnM/Afh4j96ZWz6EJzQ8S6K9/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=l8TzOSti2vWcDCJhw5YIhZ-Ia2I="
dl l22_ko_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/hxeQ9cNblNW62mFdgwr9/voS5enbe9noWf94GsYZs/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=1pF_S7sP_qwleIsr9oijNMYVvts="
dl l22_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/9cL7AM2iW72SR2Cp2UpG/kxkyqeDCZhnF6HoN1GqZ/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=SBr8btuEEX1GnZDxlNPw_SHvF7o="
dl l22_ru_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/VVv0zL4u4Pc7fZfhXCkv/Wf3huEb3hjn4ZWaqPIhn/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=oZfyEDOVrAvdKkrVg9Bkd4vNxvA="
dl l23_ko_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/nGsd7dnpac8hhQDMB8QP/xYZSX9mi3xtUHDSUub2m/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=C2HciHwaQPnwuYU0-SPKUumHES0="
dl l23_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/h9zN1NWAuOtxgIdgLvM5/loj1TFEKppaLi7x5QPbj/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=UqaTScyobTpkdXaU9XUTB57VWR8="
dl l23_ru_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/GgVqIwNeOiUaS23pTLoq/jyaBbKNAeePoIh4PMSa3/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=S4114jiuMME8f4dhtQoyRBJSGMo="
wait

echo "Total raw MP3 files:"
ls -1 "$RAW"/*.mp3 | wc -l
