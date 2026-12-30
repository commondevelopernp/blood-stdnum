# Online lookups

Local validation works offline. The functions in [online/](online/) build requests and interpret responses. Applications that use them must provide a `stdnum.online.Gateway` implementation.

The `send` method accepts a [Request](online.blood) with a protocol, URL, operation and text fields. It returns a vector of `Map<str, str>` rows. Return an empty vector for no matches. Use `NetworkError.Unavailable` or `NetworkError.MalformedResponse` for transport errors.

The application handles connections, certificate verification, timeouts, serialization and response parsing.

| Functions | Transport responsibilities |
|---|---|
| `eu.vat.check_vies` and `check_vies_approx` | POST JSON to the VIES REST endpoint. Return the response fields as one row of text values. |
| `by.unp.check_nalog` | Send a GET query and extract the JSON `row` object. |
| `de.handelsregisternummer.check_offeneregister` | Send `sql` and `p0` separately. Match values in `rows` to names in `columns`. |
| `ch.uid.check_uid` | Call the SOAP operation `GetByUID`. Fields starting with `uid.` belong to the composite `uid` parameter. |
| `tr.tckimlik.check_kps` | Call `TCKimlikNoDogrula` and return `TCKimlikNoDogrulaResult` as a boolean string. |
| `do.rnc.check_dgii`, `search_dgii` and `do.cedula.check_dgii` | Call `GetContribuyentes`, split records on `@@@` and decode each JSON object. A result of `0` means no rows. The library maps the response keys. |
| `do.ncf.check_dgii` | Open a DGII session, obtain `__EVENTVALIDATION` and `__VIEWSTATE`, submit the form and extract labels, values and `validation_message` from the HTML. |

The [library tests](tests/api_tests.blood) and [consumer tests](example/integration_tests.blood) use synthetic responses. They do not verify live service availability or compatibility. No HTTP or SOAP client is bundled.
