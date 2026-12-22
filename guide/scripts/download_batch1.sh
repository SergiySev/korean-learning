#!/usr/bin/env bash
set -euo pipefail
RAW=/Users/sev/Projects/experiments/korean-learning/guide/audio/raw

dl() {
  local name="$1"
  local url="$2"
  curl -sSL --fail "$url" -o "$RAW/${name}.mp3" &
}

dl hangul_ko "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/Ddb8s0mAdr3Bm3HHCaLr/4PsDAIIrDuUXWJY4o2LD/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=u2gGhzeqXKpZqWQfgsGpq77Njrw="
dl hangul_ru "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/Hi4zBGI8QGeikwPLVmBX/2tFSzSARmAj164ThYWP5/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=7PQzmO-dsgGGDn35NodTDR-sXKk="
dl batchim_ko "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/i3zSs69yJlbEAaEfQLwB/NEvYucfee9sJck5sUHaE/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=B4kjvwwBZ1yWGJpDsjFxojFzj-Q="
dl rules_ko "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/7LA2RViD1v5nlqzfkAiR/pmuP7OcdKGFnJrOwAmPb/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=PS9X7Id5mBhDxuJxdBpy_gOjmdA="
dl l1_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/hT7LXnRFycS0OQhmDpR6/ogrNQTLGE6eXzr3Tore9/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=RXaEI_xHgBFFVoxKWXm0F2DDqdc="
dl l2_ko_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/kiSg0iofGi13mk7UPZcN/XYLUi13Rr5Ad5UucIxzx/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=O_e77pkBYjkUU7h7CAVl9TEr0p8="
dl l2_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/6PkFE0UYnzuJ814lM6E9/efjfTy6Fod7TEPjRH93D/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=jcLWYxVH2VKEeKl9HYjIg9Xie94="
dl l2_ru_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/qnU1HPo6frcTZTdiOoxx/EWRKJV6pkMICIobITtLM/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=ndFV8BrUXkbVhjTpxxzU1mcGC1U="
wait

dl l3_ko_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/ffDRbu1ikYJFiZGfqwFZ/OfBxzTAf26Kw3LL5MHqo/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=XfmZybSW7XMKgZ7eupEOTxo8Nx4="
dl l3_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/mlmJzzcv6tNs6CtYgDF6/AkBbDrYPN50Jfn1PxfIJ/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=dnwcnYOMfFyA9HQeTZtT9JrCPs4="
dl l3_ru_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/KIkgEwNqdLCSbo4txFX1/ddMaRggNZLmSpyE4JHG1/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=iRrC4hZPKqjnAL0GEoWcTjqdUtY="
dl l4_ko_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/om6QL3Fge5AGOprV4QTR/4fuMt61d3fZr8bwbqtIX/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=L9Z4Fq_f4uqw8zf34oXKm1Ks6fE="
dl l4_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/zd07UGOx7La01jPNx5r3/fZeOEQdykWM1FqvqK0Bs/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=TGbmZw-BT4pIueMmCSHYR7gQMWU="
dl l4_ru_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/osAewkuzMV3ZKXkIBIXi/MsqeHl9huEKcy9nc6xmq/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=h6dVUhjGJN5BcQtiD5VjaSxJM5I="
dl l5_ko_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/RXwWkU2BwsqFZHjjxnjH/43VJ0U6uJFXMJVqoYNq5/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=5RegThLVq9p9OfAocJvFP3UkN9M="
dl l5_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/0Kf0ZNGn7Yw8vK1Vhn2e/JLd2bEhLjF8vtmDrDPAj/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=BBHJZfoIiVXqivl_6K4BTZ-w4cU="
wait

dl l5_ru_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/bx8bofYY8kyfrDBpdIXR/7YnN8pY9xUyQ5orpELbf/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=iuxP0tLgAHflJavnZNoytzF1770="
dl l6_ko_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/ptiQbILPt9ufp1k3FyGD/JUs4U8kHsQcP1u1wGucF/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=YlcQf0AqKpbyb7tf4t7LXxgWu-w="
dl l6_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/R2cwU2aU35wqE1u56NXi/4RJLGGPlt9VplMNnODbY/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=rZ9NprVL9P5C2B96bcMYGKbA05E="
dl l6_ru_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/7tAU4yBrEju397wxUS4x/8pLmlH68V6jem4TI0MBH/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=MKHtVM-md0xU2o0X0KM8I6bYaaM="
dl l7_ko_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/XXkt6rYrOQ8xfczlbZjj/ysurlxxXrfcLVI0ETFNU/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=et7YthKBWdxTciM3zAx6ChDOgGA="
dl l7_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/PoVayDn9SBksN69fXPjt/YYM3KNeuFud2CRkqupGa/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=YOVkC3ZRMjqnWunQ1YEO3jgRe9o="
dl l7_ru_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/PEJ52RkHaMcG3zi0dfK8/jeJJ8ox8d2zZ8ed3UzUN/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=CjI1OkMW_nOnhez4ghWaF8x9KGU="
dl l8_ko_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/lTbVWiz29GqCTPQqntCo/cm0em15dGZkOOBR9L1de/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=o3ku3UQtuht5EYW7QuRW2ctPFEs="
wait

dl l8_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/1Z3ZnfGtNJMUYaIz38t3/NPvUNW3wazcFYy9sibYn/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=ngaN3q1slMFnbccMXMsa0piWAio="
dl l8_ru_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/MzGYST3OjeeFHfnF2CK3/JJUUEt5JsugLSayCHiNh/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=r7GSbNLsK214eusWxWD2z55UJKw="
dl l9_ko_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/pHIevEif5vPfMwFv8ORf/zhPDH4wDf95hLhvBVrF1/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=qAOodi4x6U3kQ-Ont0E4gB4Jyr4="
dl l9_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/2yfFw8Qt9bI40NlEeRPo/SZmntXgPapmNNXv4pCWt/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=P76Ng7WSzoYu36RdnEatL5kcLxU="
dl l9_ru_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/pNN9csuf7ju1Kw34Me2X/PGEwIu0hsta9mgTJ5S0h/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=zgmL5sqxax6H4tfkVJFzYNHyUAM="
dl l10_ko_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/LhMYxXXE5KTOXTmUbcVi/oUhNR1iWzXw0yS4lL1gS/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=vRo2fYUFICm9JLfyZ6Sqnp-2hgQ="
dl l10_ko_ex "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/vgCMOK37p5M0drBG9ZqL/YODnvoCS8XhYcRs3wLUF/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=n8UGSCV4xgSTQK59SHUCGHWNCp4="
dl l10_ru_words "https://elevenlabsusercontent.com/database/workspace/e09ef8458bdb4760bf0c346f01fa8983/content_generation/LTJ2pk6afrmb6wdnfozk/t27y3eR4adhVxBRpTUSG/content.mp3?Expires=1798124400&KeyName=assets-cdn-key-1&Signature=-TH4g__jMySExUIhvdLP3IukUgw="
wait

echo "Downloaded count:"
ls -1 "$RAW"/*.mp3 | wc -l
