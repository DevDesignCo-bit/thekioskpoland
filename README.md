# The Kiosk Polska - jednorazowy zakup SMS Premium

Local HTML proposal based on the supplied Polish design. The help pages reuse the The Kiosk Serbia one-off legal-page template. Original supplied screenshots are preserved in the local folder; the landing uses the supplied `img.png` copied without changes to `assets/hero.png`.

## Open

- Landing: `index.html`.
- Footer: `contact.html`, `terms.html`, `imprint.html`, `publisher.html`.
- Supporting pages: `withdrawal.html`, `privacy.html`.
- Downloadable documents: `regulamin.txt`, `formularz-odstapienia.txt`.
- SMS copy for integration review: `sms-samples.txt`.

The green DOŁĄCZ button links to **https://tkiosk.co/Rkab**, as requested. The local page does not submit a phone number or simulate activation. The remote short link's behavior and billing flow are controlled by its provider and were not tested. Email links open the visitor's email application. The withdrawal page supports a text download and printing.

The supplied full `The Kiosk Magazines` logo is used on all footer/help pages; the landing retains its supplied hero unchanged. At the user's request, the price is small and directly below the main button, matching the supplied PNG. The duplicate large price has been removed from the SMS panel. This visual preference does not satisfy the previously checked 60% price-to-shortcode size ratio with the current large shortcode; resolve the final required disclosure layout with Mobiltek before publication.

## Offer data - one place to edit

Edit `offer.json`, then run `python build.py` from this folder. Python standard library only; no installation or network request is needed. The builder regenerates the landing, legal pages, document downloads and sample SMS copy together.

Current values requested/confirmed by the user:

- Provider: **MOBYRION SAS**, following the user's final correction.
- Model: one-off Premium SMS, **no recurring subscription**.
- Price including VAT: **XX PLN**, intentionally left as requested.
- Access period: **XX**, not supplied; no duration is assumed.
- Shortcode: **XXXY**, from the design, not a provisioned number.
- Keyword: **KIOSK**, from the design; Mobiltek must confirm provisioning.
- Support email: **support@thekiosk.com**, confirmed by the user for this Polish offer.
- Support telephone: **XX**, not supplied. No number from another country has been reused.

Do not publish this placeholder offer or use the SMS samples for live billing. The local HTML is marked `noindex, nofollow` while these fields remain unresolved. No deployment was requested or performed.

## Legal and commercial points for the Mobiltek review

The Polish terms are a draft adapted to the described one-off service, not a legal compliance certificate. Before use, have the final service-specific text and actual SMS flow reviewed by Mobiltek and Polish legal counsel, especially the classification of the product as digital content/access, formation of the contract, delivery timing, withdrawal and complaint handling.

1. The user has selected MOBYRION SAS as the consumer-facing provider and intended provider of the additional service. That selection does **not** prove an existing UKE entry or a signed Mobiltek agreement. Confirm that the agreement, actual content-supply chain and UKE registration identify the same responsible entity before launch.
2. Playwing LTD and MOBYRION SAS are distinct legal entities. This package does not invent their ownership, agency, licensing or intercompany contractual relationship. If Mobiltek still requests that explanation, the business/legal team must supply it. Consumer pages identify MOBYRION SAS consistently.
3. Complete the price (VAT-inclusive), access duration, shortcode, support telephone, supported operators and keyword. Verify billing triggers, any supplementary charges, confirmation delivery, refunds and when access starts with Mobiltek. All current copy describes one paid order, not automatic renewal.
4. The page does not collect or fabricate a waiver of withdrawal rights. Merely sending KIOSK, accessing content or accepting general terms is not treated as the required separate express consent/acknowledgement. Where a lawful digital-content exception is intended, implement the required informed express consent, acknowledgement, proof and durable confirmation in the real flow. Otherwise preserve applicable withdrawal rights.
5. Provide the consumer with the contract confirmation and withdrawal information/form on an appropriate durable medium. The downloadable terms are supplied for this purpose but a mutable public URL alone is not proof that the provider fulfilled its delivery obligation.
6. Complaint contact and handling must be operational, including the 14-day response described in the draft. Telecom-operator billing complaints do not replace the consumer's complaint route to the content provider.
7. The privacy page is a proposed notice for the described service. Validate controller/processor roles, recipients, lawful bases, retention criteria, international transfers, hosting logs and any eventual analytics/cookies against the actual portal and payment stack before publication. No unsupported analytics or phone collection was added to this static landing.
8. Company name, French address, SAS form, SIREN, SIRET, share capital and president were checked against INPI. The VAT number is reported consistently by public company directories but should be verified with the company's tax records/VIES before commercial use. The public registers do not publish a support telephone.
9. The terms apply Polish law and preserve the consumer's competent courts rather than imposing exclusive French jurisdiction. The obsolete EU ODR platform link was not added.
10. The live content portal's existing general legal pages still identify other Playwing entities. This local package does not edit that remote portal. For the Polish offer, ensure the portal footer and SMS confirmations link to the final Polish MOBYRION terms after publication, rather than an unrelated global subscription contract.

## Sources consulted - 26 November 2026

- UKE register guidance and the actual additional-service provider: https://bip.uke.gov.pl/zgloszenia-do-rejestru-numerow-d-rejestru-premium/zgloszenia-do-rejestru-numerow-d-rejestru-premium-rate,6.html
- Premium SMS public price disclosure, including the 60% minimum font-size ratio, article 341: https://eli.gov.pl/api/acts/DU/2024/1221/text.html
- Polish consumer-rights statute, notably articles 7a, 27-38 and 43j-43o: https://eli.gov.pl/api/acts/DU/2024/1796/text.html
- UOKiK, withdrawal information and digital-content exception requirements: https://prawakonsumenta.uokik.gov.pl/pytania-i-odpowiedzi/prawo-do-informacji/
- UOKiK, withdrawal and refunds: https://prawakonsumenta.uokik.gov.pl/prawo-odstapienia-od-umowy/ and https://prawakonsumenta.uokik.gov.pl/prawo-odstapienia-od-umowy/skutek/
- Rome I, article 6: https://eur-lex.europa.eu/legal-content/pl/ALL/?uri=CELEX:32008R0593
- Brussels I bis, consumer jurisdiction: https://eur-lex.europa.eu/legal-content/en/ALL/?uri=CELEX:32012R1215 and C-98/20: https://eur-lex.europa.eu/legal-content/pl/ALL/?uri=CELEX:62020CO0098
- GDPR, article 13: https://eur-lex.europa.eu/eli/reg/2016/679/oj?locale=PL
- INPI, MOBYRION 934316720: https://data.inpi.fr/entreprises/934316720
- Public company directories (VAT cross-check): https://www.deedz.fr/entreprise/mobyrion-934316720 and https://entreprises.lefigaro.fr/mobyrion-75/entreprise-934316720
- Polish support address: support@thekiosk.com, supplied by the user (supersedes the address previously found on the general portal).

## Validation

Static links, assets, accessible IDs, offer consistency, legal downloads and a separate configuration-regeneration check were verified locally. No supported browser preview is available in this environment, so rendered mobile/desktop appearance and real SMS delivery have not been browser/device tested.
