# blood-stdnum

[![CI](https://github.com/commondevelopernp/blood-stdnum/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/commondevelopernp/blood-stdnum/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-LGPL--2.1--or--later-blue)](LICENSE)

A native [Blood](https://blood-lang.org/) library for parsing, validating and
reformatting standard numbers and codes. It handles identifiers such as ISBNs,
bank accounts, tax numbers, national identity numbers and barcodes.

[Nicolás Porchia](https://github.com/commondevelopernp) wrote and maintains this
port of [python-stdnum](https://github.com/arthurdejong/python-stdnum) by Arthur de Jong
and contributors. The Blood package is named [`stdnum`](package.blood).
It runs without Python.

## Available formats

The [complete format catalog](CATALOG.md) lists all 249 module paths, links to
their implementations and shows which functions each provides. These include
246 validators and three compatibility aliases (`iso9362`, `sk.ico` and `sk.rc`).

| Category | Examples |
| --- | --- |
| Books, music and publications | [ISBN](src/isbn.blood), [ISSN](src/issn.blood), [ISMN](src/ismn.blood), [ISRC](src/isrc.blood) |
| Banking and finance | [IBAN](src/iban.blood), [BIC](src/bic.blood), [ISIN](src/isin.blood), [CUSIP](src/cusip.blood), [LEI](src/lei.blood) |
| Products and transport | [EAN](src/ean.blood), [GS1-128](src/gs1_128.blood), [IMO](src/imo.blood), [ISO 6346](src/iso6346.blood) |
| Tax and business registration | [EU VAT](src/eu/vat.blood), [Argentine CUIT](src/ar/cuit.blood), [Brazilian CNPJ](src/br/cnpj.blood), [US EIN](src/us/ein.blood) |
| Personal identification | [Spanish DNI](src/es/dni.blood), [Brazilian CPF](src/br/cpf.blood), [Canadian SIN](src/ca/sin.blood), [US SSN](src/us/ssn.blood) |
| Devices and networks | [IMEI](src/imei.blood), [IMSI](src/imsi.blood), [MAC](src/mac.blood), [MEID](src/meid.blood) |

Generic check digit algorithms include [Verhoeff](src/verhoeff.blood),
[Damm](src/damm.blood), [Luhn and Luhn mod N](src/luhn.blood) and
[ISO/IEC 7064](src/iso7064) systems Mod 11,2, Mod 37,2, Mod 97,10,
Mod 11,10 and Mod 37,36.

## Interface

Pass numbers as strings to preserve leading zeroes. For example, the ISBN
module returns the compact number on success and identifies an incorrect check
digit on failure.

```blood
test "ISBN validation" {
    assert stdnum.isbn.validate("978-9024538270")? == "9789024538270"
    assert (try stdnum.isbn.validate("978-9024538271")) is .Err(.InvalidChecksum)
    assert !stdnum.isbn.is_valid("978-9024538271")
    assert stdnum.isbn.format("9789024538270")? == "978-90-245-3827-0"
}
```

- `validate(number)` checks the number and returns its normalized representation.
- `is_valid(number)` returns a boolean. Every registered module provides both functions.
- `compact(number)` removes separators and applies format-specific normalization. It is available on 241 paths.
- `format(number)` returns the preferred display form. It is available on 128 paths.

Use `validate` before relying on a number. Both `compact` and `format` can
accept invalid input. A successful local check cannot establish whether a number
was issued, remains active or belongs to a particular person.

Some modules also calculate check digits, convert between formats or extract
fields. For example, `stdnum.luhn.calc_check_digit("7992739871")?` returns `"3"`.

### Error handling and lookup by name

Blood exposes four `stdnum.ValidationError` cases, `InvalidFormat`,
`InvalidLength`, `InvalidChecksum` and `InvalidComponent`. Use `?` to
propagate an error or `try` to inspect it as in the [API tests](tests/api_tests.blood).

Use `stdnum.formats()` to list the available keys and
`stdnum.get_cc_module("ES", "vat")` to resolve a country alias.
For a format selected at runtime, use `stdnum.validate("iban", number)?` or
`stdnum.is_valid("iban", number)`. An unknown key yields `InvalidComponent` or
`false` respectively. Dynamic dispatch and date-dependent checks need
`std.sys.Clock`. The [example application](example/main.blood) supplies it
through `std.sys.Host`.

## Requirements and installation

Use [Blood 0.0.28](https://github.com/anomalyco/blood/releases/tag/v0.0.28)
and Clang for native builds. Put Clang on `PATH` or set `BLOOD_CC`.
Blood is in pre-alpha. This port has been tested on Windows x86-64 and
Ubuntu 24.04 x86-64 with the indicated compiler.

From your Blood application, install [blood-stdnum v0.1.1](https://github.com/commondevelopernp/blood-stdnum/releases/tag/v0.1.1).

```sh
blood pkg add https://github.com/commondevelopernp/blood-stdnum.git --tag v0.1.1 --name stdnum --caps Clock
blood check
```

Use `--name stdnum` because the repository name contains a hyphen. Blood
requires the `Clock` capability when checking the fetched package, even if
your code only calls a validator that does not read the date. If your
application declares a capability list, include `.Clock` in it.

Commit your application's `package.lock` to pin the resolved revisions.
The [root manifest](package.blood) declares the official Blood `regex` package.
The library reads its 18 [embedded registries](SOURCES.md) in memory.

To try the example from a checkout, run the following commands at the repository root.

```sh
blood pkg fetch
blood --frozen check
blood --frozen test --engine native
blood --frozen run --dev consumer.main
```

The example prints three normalized or formatted identifiers.

```text
54362315K
978-90-245-3827-0
GB82WEST12345698765432
```

## Compatibility with python-stdnum

Version 0.1.1 follows the rules and data in [python-stdnum 2.2](https://github.com/arthurdejong/python-stdnum/tree/5d4a10ac3b3af81ebb4c30081f78073fc5b1f349).
The following differences matter when porting an application.

- Functions with a `_with` suffix accept explicit options. For example, `stdnum.iban.validate_with(number, false)` skips additional domestic validation. Unsuffixed functions use the defaults.
- Date helpers return ISO strings. Homogeneous tuples become vectors and metadata uses string maps. Optional results can be `Option` values, empty strings or empty collections. GS1-128 `info` and `encode` use encoded text for decimal and date fields.
- Country paths retain `in_` and `is_`. Write `stdnum.r#do.rnc` in Blood and `"do.rnc"` in the dynamic registry.
- Blood uses fixed-width integers and input limits. Long modular calculations process digits incrementally. Helpers can behave differently on out-of-domain input.
- [Online lookups](ONLINE.md) require an application-provided HTTP or SOAP transport. Tests use synthetic responses. Live services have not been verified. Local validation sends no data.

## Tests and security

[CI](https://github.com/commondevelopernp/blood-stdnum/actions/workflows/ci.yml)
runs the native tests, example, Python comparison and security checks for each
new commit, including intermediate commits in a push. It also checks pull request
merges and runs weekly. On pushes to this repository, CI also installs the
exact commit in a new Blood project and runs the ISBN test above.
See [SECURITY.md](SECURITY.md) for scanner coverage
and private vulnerability reporting.

The workspace contains 261 native tests. To run the optional differential
suite, use Python 3.11 or later and a trusted copy of the pinned upstream project.

```sh
git clone https://github.com/arthurdejong/python-stdnum.git ../python-stdnum
git -C ../python-stdnum checkout 5d4a10ac3b3af81ebb4c30081f78073fc5b1f349
python tools/compare.py ../python-stdnum
```

The [comparison tool](tools/compare.py) checks 34,181 validation and error
cases, 6,131 scalar helper results and 29,880 seeded mutations and random
inputs. It uses upstream examples and doctests as inputs. These 70,192 checks
sample local behavior and do not establish complete equivalence.

For standalone GS1 fields 7250 and 7251, the comparison preserves four-digit
years. Some platforms drop leading zeroes when Python formats years before
1000 with `strftime("%Y")`. The tool reconstructs the expected year from the
date parsed by Python and still compares the entire encoded value.

## Copyright and license

Native Blood port © 2026 Nicolás Porchia, author and maintainer.
Original python-stdnum © 2010–2026 Arthur de Jong and contributors.
See [AUTHORS.md](AUTHORS.md) and the [full upstream notices](NOTICE.md).

This library is free software under the [GNU Lesser General Public License,
version 2.1 or later](LICENSE) (`LGPL-2.1-or-later`). It comes without warranty.

## Feedback and bug reports

Open a [GitHub issue](https://github.com/commondevelopernp/blood-stdnum/issues)
to report a bug or suggest a format. Include the Blood version, a synthetic
example and the expected result. Please report security issues [privately](SECURITY.md).
