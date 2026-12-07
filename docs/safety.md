[← Back to README](../README.md)

# Safety and rules

## Rules

These rules come from `AGENT.md` and `SKILL.md`:

- Ratings come only from Google Maps.
- No invented phone numbers, addresses or ratings. Anything missing is `-`.
- Only business listings are collected; the agent does not research individual people.
- Sources whose terms of use are unclear count as risky and are not used. Bulk LinkedIn scraping is not allowed.
- Business-directory sites and Maps ad-redirect links are not accepted as an agency's website.
- Turkish characters (İ, ı, ş, ğ, ç, ö, ü) are kept as they are.

Known problems and how the skill handles them:

- Sponsored results link through `google.com/aclk?...`, so they are not treated as real websites.
- If a site has an SSL certificate error, its e-mail is recorded as `-`.
- Turkish ratings use a decimal comma (`4,9`), which is converted before comparing.
- The district is parsed from `<District>/<Province>` in the address. In small provinces it is usually `Merkez` (the central district).
