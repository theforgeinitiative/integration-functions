from google.cloud import bigquery

_ROLES_QUERY = """
SELECT
  c.id                              AS contact_id,
  r.barcode,
  c.google_group_c                  AS google_group_email,
  c.discord_id_c                    AS discord_id,
  r.coach,
  r.certifier,
  r.keyholder,
  r.steward
FROM `tfi-data.checkmein.roles` r
LEFT JOIN `tfi-data.salesforce.contact` c
  ON c.tfi_barcode_for_button_c = r.barcode
  AND c.is_deleted IS NOT TRUE
  AND c._fivetran_deleted IS NOT TRUE
ORDER BY r.barcode
"""


class BigQueryClient:
    def __init__(self):
        self._client = bigquery.Client()

    def get_role_members(self) -> list[dict]:
        rows = self._client.query(_ROLES_QUERY).result()
        return [
            {
                "contact_id": row.contact_id or "",
                "barcode": row.barcode or "",
                "google_group_email": row.google_group_email or "",
                "discord_id": row.discord_id or "",
                "coach": bool(row.coach),
                "certifier": bool(row.certifier),
                "keyholder": bool(row.keyholder),
                "steward": bool(row.steward),
            }
            for row in rows
        ]
