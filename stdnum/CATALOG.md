# Catálogo de módulos

Cada ruta admite las funciones locales `validate` e `is_valid`. En la última columna se muestran las operaciones adicionales, sin repetir las variantes con sufijo `_with`. Los enlaces abren la implementación en Blood. Las funciones de consulta externa se explican en [ONLINE.md](ONLINE.md).

| Ruta | Identificador | Otras funciones locales |
|---|---|---|
| [`ad.nrt`](src/ad/nrt.blood) | NRT (Número de Registre Tributari, Andorra tax number) | `compact`, `format` |
| [`al.nipt`](src/al/nipt.blood) | NIPT, NUIS (Numri i Identifikimit për Personin e Tatueshëm, Albanian tax number) | `compact` |
| [`ar.cbu`](src/ar/cbu.blood) | CBU (Clave Bancaria Uniforme, Argentine bank account number) | `compact`, `calc_check_digit`, `format` |
| [`ar.cuit`](src/ar/cuit.blood) | CUIT (Código Único de Identificación Tributaria, Argentinian tax number) | `compact`, `calc_check_digit`, `format` |
| [`ar.dni`](src/ar/dni.blood) | DNI (Documento Nacional de Identidad, Argentinian national identity nr.) | `compact`, `format` |
| [`at.businessid`](src/at/businessid.blood) | Austrian Company Register Numbers | `compact` |
| [`at.postleitzahl`](src/at/postleitzahl.blood) | Postleitzahl (Austrian postal code) | `compact`, `info` |
| [`at.tin`](src/at/tin.blood) | Abgabenkontonummer (Austrian tax identification number) | `compact`, `calc_check_digit`, `info`, `format` |
| [`at.uid`](src/at/uid.blood) | UID (Umsatzsteuer-Identifikationsnummer, Austrian VAT number) | `compact`, `calc_check_digit` |
| [`at.vnr`](src/at/vnr.blood) | VNR, SVNR, VSNR (Versicherungsnummer, Austrian social security number) | `compact`, `calc_check_digit` |
| [`au.abn`](src/au/abn.blood) | ABN (Australian Business Number) | `compact`, `calc_check_digits`, `format` |
| [`au.acn`](src/au/acn.blood) | ACN (Australian Company Number) | `compact`, `calc_check_digit`, `format`, `to_abn` |
| [`au.tfn`](src/au/tfn.blood) | TFN (Australian Tax File Number) | `compact`, `checksum`, `format` |
| [`az.voen`](src/az/voen.blood) | VÖEN (Vergi ödəyicisinin eyniləşdirmə nömrəsi, Azerbaijan tax number) | `compact` |
| [`be.bis`](src/be/bis.blood) | BIS (Belgian BIS number) | `compact`, `format`, `get_birth_year`, `get_birth_month`, `get_birth_date`, `get_gender` |
| [`be.eid`](src/be/eid.blood) | eID Number (Belgian electronic Identity Card Number) | `compact`, `format` |
| [`be.iban`](src/be/iban.blood) | Belgian IBAN (International Bank Account Number) | `to_bic`, `compact`, `format`, `info` |
| [`be.nn`](src/be/nn.blood) | NN, NISS, RRN (Belgian national number) | `compact`, `format`, `get_birth_year`, `get_birth_month`, `get_birth_date`, `get_gender` |
| [`be.ogm_vcs`](src/be/ogm_vcs.blood) | Belgian OGM-VCS | `compact`, `calc_check_digits`, `format` |
| [`be.ssn`](src/be/ssn.blood) | SSN, INSZ, NISS (Belgian social security number) | `compact`, `guess_type`, `format`, `get_birth_year`, `get_birth_month`, `get_birth_date`, `get_gender` |
| [`be.vat`](src/be/vat.blood) | BTW, TVA, NWSt, ondernemingsnummer (Belgian enterprise number) | `compact`, `checksum` |
| [`bg.egn`](src/bg/egn.blood) | EGN (ЕГН, Единен граждански номер, Bulgarian personal identity codes) | `compact`, `calc_check_digit`, `get_birth_date` |
| [`bg.pnf`](src/bg/pnf.blood) | PNF (ЛНЧ, Личен номер на чужденец, Bulgarian number of a foreigner) | `compact`, `calc_check_digit` |
| [`bg.vat`](src/bg/vat.blood) | VAT (Идентификационен номер по ДДС, Bulgarian VAT number) | `compact`, `calc_check_digit_legal`, `calc_check_digit_other` |
| [`bic`](src/bic.blood) | BIC (ISO 9362 Business identifier codes) | `compact`, `format` |
| [`bitcoin`](src/bitcoin.blood) | Bitcoin address | `compact`, `b58decode`, `bech32_checksum`, `b32decode` |
| [`br.cnpj`](src/br/cnpj.blood) | CNPJ (Cadastro Nacional da Pessoa Jurídica, Brazilian company identifier) | `compact`, `calc_check_digits`, `format` |
| [`br.cpf`](src/br/cpf.blood) | CPF (Cadastro de Pessoas Físicas, Brazilian national identifier) | `compact`, `format` |
| [`by.unp`](src/by/unp.blood) | УНП, UNP (Учетный номер плательщика, the Belarus VAT number) | `compact`, `calc_check_digit` |
| [`ca.bc_phn`](src/ca/bc_phn.blood) | BC PHN (British Columbia Personal Health Number) | `compact`, `calc_check_digit`, `format` |
| [`ca.bn`](src/ca/bn.blood) | BN (Canadian Business Number) | `compact` |
| [`ca.sin`](src/ca/sin.blood) | SIN (Canadian Social Insurance Number) | `compact`, `format` |
| [`casrn`](src/casrn.blood) | CAS RN (Chemical Abstracts Service Registry Number) | `compact`, `calc_check_digit` |
| [`cfi`](src/cfi.blood) | CFI (ISO 10962 Classification of Financial Instruments) | `compact`, `info` |
| [`ch.esr`](src/ch/esr.blood) | ESR, ISR, QR-reference (reference number on Swiss payment slips) | `compact`, `calc_check_digit`, `format` |
| [`ch.ssn`](src/ch/ssn.blood) | Swiss social security number ("Sozialversicherungsnummer") | `compact`, `format` |
| [`ch.uid`](src/ch/uid.blood) | UID (Unternehmens-Identifikationsnummer, Swiss business identifier) | `compact`, `calc_check_digit`, `format` |
| [`ch.vat`](src/ch/vat.blood) | VAT, MWST, TVA, IVA, TPV (Mehrwertsteuernummer, the Swiss VAT number) | `compact`, `format` |
| [`cl.rut`](src/cl/rut.blood) | RUT (Rol Único Tributario, Chilean national tax number) | `compact`, `calc_check_digit`, `format` |
| [`cn.ric`](src/cn/ric.blood) | RIC No. (Chinese Resident Identity Card Number) | `compact`, `get_birth_date`, `get_birth_place`, `calc_check_digit`, `format` |
| [`cn.uscc`](src/cn/uscc.blood) | USCC (Unified Social Credit Code, 统一社会信用代码, China tax number) | `compact`, `calc_check_digit`, `format` |
| [`co.nit`](src/co/nit.blood) | NIT (Número De Identificación Tributaria, Colombian identity code) | `compact`, `calc_check_digit`, `format` |
| [`cr.cpf`](src/cr/cpf.blood) | CPF (Cédula de Persona Física, Costa Rica physical person ID number) | `compact`, `format` |
| [`cr.cpj`](src/cr/cpj.blood) | CPJ (Cédula de Persona Jurídica, Costa Rica tax number) | `compact`, `format` |
| [`cr.cr`](src/cr/cr.blood) | CR (Cédula de Residencia, Costa Rica foreigners ID number) | `compact`, `format` |
| [`cu.ni`](src/cu/ni.blood) | NI (Número de identidad, Cuban identity card numbers) | `compact`, `get_birth_date`, `get_gender` |
| [`cusip`](src/cusip.blood) | CUSIP number (financial security identification number) | `compact`, `calc_check_digit`, `to_isin` |
| [`cy.vat`](src/cy/vat.blood) | Αριθμός Εγγραφής Φ.Π.Α. (Cypriot VAT number) | `compact`, `calc_check_digit` |
| [`cz.bankaccount`](src/cz/bankaccount.blood) | Czech bank account number | `compact`, `info`, `to_bic`, `format` |
| [`cz.dic`](src/cz/dic.blood) | DIČ (Daňové identifikační číslo, Czech VAT number) | `compact`, `calc_check_digit_legal`, `calc_check_digit_special` |
| [`cz.ico`](src/cz/ico.blood) | IČO (Identifikační číslo osoby, Czech organisation identifier) | `compact`, `calc_check_digit` |
| [`cz.rc`](src/cz/rc.blood) | RČ (Rodné číslo, the Czech birth number) | `compact`, `get_birth_date`, `format` |
| [`damm`](src/damm.blood) | The Damm algorithm | `checksum`, `calc_check_digit` |
| [`de.handelsregisternummer`](src/de/handelsregisternummer.blood) | Handelsregisternummer (German company register number) | `compact`, `court_name` |
| [`de.idnr`](src/de/idnr.blood) | IdNr (Steuerliche Identifikationsnummer, German personal tax number) | `compact`, `format` |
| [`de.leitweg`](src/de/leitweg.blood) | Leitweg-ID, a buyer reference or routing identifier for electronic invoices | `compact` |
| [`de.stnr`](src/de/stnr.blood) | St.-Nr. (Steuernummer, German tax number) | `compact`, `guess_regions`, `to_regional_number`, `to_country_number`, `format` |
| [`de.vat`](src/de/vat.blood) | Ust ID Nr. (Umsatzsteur Identifikationnummer, German VAT number) | `compact` |
| [`de.wkn`](src/de/wkn.blood) | Wertpapierkennnummer (German securities identification code) | `compact`, `to_isin` |
| [`dk.cpr`](src/dk/cpr.blood) | CPR (personnummer, the Danish citizen number) | `compact`, `checksum`, `get_birth_date`, `format` |
| [`dk.cvr`](src/dk/cvr.blood) | CVR (Momsregistreringsnummer, Danish VAT number) | `compact`, `checksum` |
| [`do.cedula`](src/do/cedula.blood) | Cedula (Dominican Republic national identification number) | `compact`, `format` |
| [`do.ncf`](src/do/ncf.blood) | NCF (Números de Comprobante Fiscal, Dominican Republic receipt number) | `compact` |
| [`do.rnc`](src/do/rnc.blood) | RNC (Registro Nacional del Contribuyente, Dominican Republic tax number) | `compact`, `calc_check_digit`, `format` |
| [`dz.nif`](src/dz/nif.blood) | NIF, sometimes N.I.F. (Numéro d'Identification Fiscale, Algeria tax number) | `compact`, `format` |
| [`ean`](src/ean.blood) | EAN (International Article Number) | `compact`, `calc_check_digit` |
| [`ec.ci`](src/ec/ci.blood) | CI (Cédula de identidad, Ecuadorian personal identity code) | `compact` |
| [`ec.ruc`](src/ec/ruc.blood) | RUC (Registro Único de Contribuyentes, Ecuadorian company tax number) | `compact` |
| [`ee.ik`](src/ee/ik.blood) | Isikukood (Estonian Personal ID number) | `compact`, `get_birth_date`, `get_gender`, `calc_check_digit` |
| [`ee.kmkr`](src/ee/kmkr.blood) | KMKR (Käibemaksukohuslase, Estonian VAT number) | `compact`, `checksum` |
| [`ee.registrikood`](src/ee/registrikood.blood) | Registrikood (Estonian organisation registration code) | `compact`, `calc_check_digit` |
| [`eg.tn`](src/eg/tn.blood) | Tax Registration Number (الرقم الضريبي, Egypt tax number) | `compact`, `format` |
| [`es.cae`](src/es/cae.blood) | CAE (Código de Actividad y Establecimiento, Spanish activity establishment code) | `compact` |
| [`es.ccc`](src/es/ccc.blood) | CCC (Código Cuenta Corriente, Spanish Bank Account Code) | `compact`, `format`, `calc_check_digits`, `to_iban` |
| [`es.cif`](src/es/cif.blood) | CIF (Código de Identificación Fiscal, Spanish company tax number) | `calc_check_digits`, `split`, `compact` |
| [`es.cups`](src/es/cups.blood) | CUPS (Código Unificado de Punto de Suministro, Spanish meter point number) | `compact`, `format`, `calc_check_digits` |
| [`es.dni`](src/es/dni.blood) | DNI (Documento Nacional de Identidad, Spanish personal identity codes) | `compact`, `calc_check_digit` |
| [`es.iban`](src/es/iban.blood) | Spanish IBAN (International Bank Account Number) | `to_ccc`, `compact`, `format` |
| [`es.nie`](src/es/nie.blood) | NIE (Número de Identificación de Extranjero, Spanish foreigner number) | `calc_check_digit`, `compact` |
| [`es.nif`](src/es/nif.blood) | NIF (Número de Identificación Fiscal, Spanish VAT number) | `compact` |
| [`es.postal_code`](src/es/postal_code.blood) | Postcode (the Spanish postal code) | `compact` |
| [`es.referenciacatastral`](src/es/referenciacatastral.blood) | Referencia Catastral (Spanish real estate property id) | `compact`, `format`, `calc_check_digits` |
| [`eu.at_02`](src/eu/at_02.blood) | SEPA Identifier of the Creditor (AT-02) | `compact`, `calc_check_digits` |
| [`eu.banknote`](src/eu/banknote.blood) | Euro banknote serial numbers | `compact`, `checksum` |
| [`eu.ecnumber`](src/eu/ecnumber.blood) | EC Number (European Community number) | `compact`, `calc_check_digit` |
| [`eu.eic`](src/eu/eic.blood) | EIC (European Energy Identification Code) | `compact`, `calc_check_digit` |
| [`eu.excise`](src/eu/excise.blood) | European Excise Number | `compact` |
| [`eu.nace`](src/eu/nace.blood) | NACE (classification for businesses in the European Union) | `compact`, `info`, `get_label`, `label`, `format` |
| [`eu.oss`](src/eu/oss.blood) | OSS (European VAT on e-Commerce - One Stop Shop) | `compact` |
| [`eu.vat`](src/eu/vat.blood) | VAT (European Union VAT number) | `compact`, `guess_country` |
| [`fi.alv`](src/fi/alv.blood) | ALV nro (Arvonlisäveronumero, Finnish VAT number) | `compact`, `checksum` |
| [`fi.associationid`](src/fi/associationid.blood) | Finnish Association Identifier | `compact`, `format` |
| [`fi.hetu`](src/fi/hetu.blood) | HETU (Henkilötunnus, Finnish personal identity code) | `compact`, `format` |
| [`fi.veronumero`](src/fi/veronumero.blood) | Veronumero (Finnish individual tax number) | `compact` |
| [`fi.ytunnus`](src/fi/ytunnus.blood) | Y-tunnus (Finnish business identifier) | `compact`, `format` |
| [`figi`](src/figi.blood) | FIGI (Financial Instrument Global Identifier) | `compact`, `calc_check_digit` |
| [`fo.vn`](src/fo/vn.blood) | V-number (Vinnutal, Faroe Islands tax number) | `compact`, `format` |
| [`fr.accise`](src/fr/accise.blood) | n° d'accise (French number to identify taxpayers of excise taxes) | `compact` |
| [`fr.nif`](src/fr/nif.blood) | NIF (Numéro d'Immatriculation Fiscale, French tax identification number) | `compact`, `calc_check_digits`, `format` |
| [`fr.nir`](src/fr/nir.blood) | NIR (French personal identification number) | `compact`, `calc_check_digits`, `format` |
| [`fr.rcs`](src/fr/rcs.blood) | RCS (French trade registration number for commercial companies) | `compact`, `format`, `to_siren` |
| [`fr.siren`](src/fr/siren.blood) | SIREN (a French company identification number) | `compact`, `to_tva`, `format` |
| [`fr.siret`](src/fr/siret.blood) | SIRET (a French company establishment identification number) | `compact`, `to_siren`, `to_tva`, `format` |
| [`fr.tva`](src/fr/tva.blood) | n° TVA (taxe sur la valeur ajoutée, French VAT number) | `compact`, `to_siren` |
| [`gb.nhs`](src/gb/nhs.blood) | NHS (United Kingdom National Health Service patient identifier) | `compact`, `checksum`, `format` |
| [`gb.sedol`](src/gb/sedol.blood) | SEDOL number (Stock Exchange Daily Official List number) | `compact`, `calc_check_digit`, `to_isin` |
| [`gb.upn`](src/gb/upn.blood) | UPN (English Unique Pupil Number) | `compact`, `calc_check_digit` |
| [`gb.utr`](src/gb/utr.blood) | UTR (United Kingdom Unique Taxpayer Reference) | `compact`, `calc_check_digit` |
| [`gb.vat`](src/gb/vat.blood) | VAT (United Kingdom (and Isle of Man) VAT registration number) | `compact`, `checksum`, `format` |
| [`gh.tin`](src/gh/tin.blood) | TIN (Taxpayer Identification Number, Ghana tax number) | `compact`, `calc_check_digit` |
| [`gn.nifp`](src/gn/nifp.blood) | NIFp (Numéro d'Identification Fiscale Permanent, Guinea tax number) | `compact`, `format` |
| [`gr.amka`](src/gr/amka.blood) | AMKA (Αριθμός Μητρώου Κοινωνικής Ασφάλισης, Greek social security number) | `compact`, `get_birth_date`, `get_gender` |
| [`gr.vat`](src/gr/vat.blood) | FPA, ΦΠΑ, ΑΦΜ (Αριθμός Φορολογικού Μητρώου, the Greek VAT number) | `compact`, `calc_check_digit` |
| [`grid`](src/grid.blood) | GRid (Global Release Identifier) | `compact`, `format` |
| [`gs1_128`](src/gs1_128.blood) | GS1-128 (Standard to encode product information in Code 128 barcodes) | `compact`, `info`, `encode`, `format`, `normalize_date`, `normalize_field` |
| [`gt.nit`](src/gt/nit.blood) | NIT (Número de Identificación Tributaria, Guatemala tax number) | `compact`, `calc_check_digit`, `format` |
| [`hr.oib`](src/hr/oib.blood) | OIB (Osobni identifikacijski broj, Croatian identification number) | `compact` |
| [`hu.anum`](src/hu/anum.blood) | ANUM (Közösségi adószám, Hungarian VAT number) | `compact`, `checksum` |
| [`iban`](src/iban.blood) | IBAN (International Bank Account Number) | `compact`, `calc_check_digits`, `format` |
| [`id.nik`](src/id/nik.blood) | NIK (Nomor Induk Kependudukan, Indonesian identity number) | `compact`, `get_birth_date` |
| [`id.npwp`](src/id/npwp.blood) | NPWP (Nomor Pokok Wajib Pajak, Indonesian VAT Number) | `compact`, `format` |
| [`ie.pps`](src/ie/pps.blood) | PPS No (Personal Public Service Number, Irish personal number) | `compact` |
| [`ie.vat`](src/ie/vat.blood) | VAT (Irish tax reference number) | `compact`, `calc_check_digit`, `convert` |
| [`il.hp`](src/il/hp.blood) | Company Number (מספר חברה, or short ח.פ. Israeli company number) | `compact`, `format` |
| [`il.idnr`](src/il/idnr.blood) | Identity Number (Mispar Zehut, מספר זהות, Israeli identity number) | `compact`, `format` |
| [`imei`](src/imei.blood) | IMEI (International Mobile Equipment Identity) | `compact`, `imei_type`, `split`, `format` |
| [`imo`](src/imo.blood) | IMO number (International Maritime Organization number) | `compact`, `calc_check_digit`, `format` |
| [`imsi`](src/imsi.blood) | IMSI (International Mobile Subscriber Identity) | `compact`, `split`, `info` |
| [`in_.aadhaar`](src/in_/aadhaar.blood) | Aadhaar (Indian personal identity number) | `compact`, `format`, `mask` |
| [`in_.epic`](src/in_/epic.blood) | EPIC (Electoral Photo Identity Card, Indian Voter ID) | `compact` |
| [`in_.gstin`](src/in_/gstin.blood) | GSTIN (Goods and Services Tax identification number, Indian VAT number) | `compact`, `to_pan`, `info` |
| [`in_.pan`](src/in_/pan.blood) | PAN (Permanent Account Number, Indian income tax identifier) | `compact`, `info`, `mask` |
| [`in_.vid`](src/in_/vid.blood) | VID (Indian personal virtual identity number) | `compact`, `format`, `mask` |
| [`ir.kodemelli`](src/ir/kodemelli.blood) | Kod-e Melli (کد ملی, Iranian national identity code) | `compact`, `calc_check_digit`, `format` |
| [`is_.kennitala`](src/is_/kennitala.blood) | Kennitala (Icelandic personal and organisation identity code) | `compact`, `checksum`, `format` |
| [`is_.vsk`](src/is_/vsk.blood) | VSK number (Virðisaukaskattsnúmer, Icelandic VAT number) | `compact` |
| [`isan`](src/isan.blood) | ISAN (International Standard Audiovisual Number) | `split`, `compact`, `format`, `to_binary`, `to_xml`, `to_urn` |
| [`isbn`](src/isbn.blood) | ISBN (International Standard Book Number) | `compact`, `isbn_type`, `to_isbn13`, `to_isbn10`, `split`, `format` |
| [`isil`](src/isil.blood) | ISIL (International Standard Identifier for Libraries) | `compact`, `format` |
| [`isin`](src/isin.blood) | ISIN (International Securities Identification Number) | `compact`, `calc_check_digit`, `from_natid` |
| [`ismn`](src/ismn.blood) | ISMN (International Standard Music Number) | `compact`, `ismn_type`, `to_ismn13`, `split`, `format` |
| [`isni`](src/isni.blood) | ISNI (International Standard Name Identifier) | `compact`, `format` |
| [`iso11649`](src/iso11649.blood) | ISO 11649 (Structured Creditor Reference) | `compact`, `format` |
| [`iso6346`](src/iso6346.blood) | ISO 6346 (International standard for container identification) | `compact`, `calc_check_digit`, `format` |
| [`iso7064.mod_11_10`](src/iso7064/mod_11_10.blood) | The ISO 7064 Mod 11, 10 algorithm | `checksum`, `calc_check_digit` |
| [`iso7064.mod_11_2`](src/iso7064/mod_11_2.blood) | The ISO 7064 Mod 11, 2 algorithm | `checksum`, `calc_check_digit` |
| [`iso7064.mod_37_2`](src/iso7064/mod_37_2.blood) | The ISO 7064 Mod 37, 2 algorithm | `checksum`, `calc_check_digit` |
| [`iso7064.mod_37_36`](src/iso7064/mod_37_36.blood) | The ISO 7064 Mod 37, 36 algorithm | `checksum`, `calc_check_digit` |
| [`iso7064.mod_97_10`](src/iso7064/mod_97_10.blood) | The ISO 7064 Mod 97, 10 algorithm | `checksum`, `calc_check_digits` |
| [`iso9362`](src/iso9362.blood) | Alias | `compact`, `format` |
| [`isrc`](src/isrc.blood) | ISRC (International Standard Recording Code) | `compact`, `format` |
| [`issn`](src/issn.blood) | ISSN (International Standard Serial Number) | `compact`, `calc_check_digit`, `format`, `to_ean` |
| [`it.aic`](src/it/aic.blood) | AIC (Italian code for identification of drugs) | `compact`, `from_base32`, `to_base32`, `calc_check_digit`, `validate_base10`, `validate_base32` |
| [`it.codicefiscale`](src/it/codicefiscale.blood) | Codice Fiscale (Italian tax code for individuals) | `compact`, `calc_check_digit`, `get_birth_date`, `get_gender` |
| [`it.iva`](src/it/iva.blood) | Partita IVA (Italian VAT number) | `compact` |
| [`jp.cn`](src/jp/cn.blood) | CN (法人番号, hōjin bangō, Japanese Corporate Number) | `compact`, `calc_check_digit`, `format` |
| [`jp.in_`](src/jp/in_.blood) | IN (個人番号, kojin bangō, Japanese Individual Number) | `compact`, `calc_check_digit`, `format` |
| [`ke.pin`](src/ke/pin.blood) | PIN (Personal Identification Number, Kenya tax number) | `compact`, `format` |
| [`kr.brn`](src/kr/brn.blood) | BRN (사업자 등록 번호, South Korea Business Registration Number) | `compact`, `format` |
| [`kr.rrn`](src/kr/rrn.blood) | RRN (South Korean resident registration number) | `compact`, `calc_check_digit`, `get_birth_date`, `format` |
| [`lei`](src/lei.blood) | LEI (Legal Entity Identifier) | `compact` |
| [`li.peid`](src/li/peid.blood) | PEID (Liechtenstein tax code for individuals and entities) | `compact` |
| [`lt.asmens`](src/lt/asmens.blood) | Asmens kodas (Lithuanian, personal numbers) | `compact`, `calc_check_digit` |
| [`lt.pvm`](src/lt/pvm.blood) | PVM (Pridėtinės vertės mokestis mokėtojo kodas, Lithuanian VAT number) | `compact`, `calc_check_digit` |
| [`lu.tva`](src/lu/tva.blood) | TVA (taxe sur la valeur ajoutée, Luxembourgian VAT number) | `compact`, `calc_check_digits` |
| [`luhn`](src/luhn.blood) | The Luhn and Luhn mod N algorithms | `checksum`, `calc_check_digit` |
| [`lv.pvn`](src/lv/pvn.blood) | PVN (Pievienotās vērtības nodokļa, Latvian VAT number) | `compact`, `checksum`, `calc_check_digit_pers`, `get_birth_date` |
| [`ma.ice`](src/ma/ice.blood) | ICE (Identifiant Commun de l’Entreprise, التعريف الموحد للمقاولة, Morocco tax number) | `compact`, `format` |
| [`mac`](src/mac.blood) | MAC address (Media Access Control address) | `compact`, `get_manufacturer`, `get_oui`, `get_iab`, `is_unicast`, `is_multicast`, `is_broadcast`, `is_universally_administered`, `is_locally_administered`, `to_eui48` |
| [`mc.tva`](src/mc/tva.blood) | n° TVA (taxe sur la valeur ajoutée, Monacan VAT number) | `compact` |
| [`md.idno`](src/md/idno.blood) | IDNO (Moldavian company identification number) | `compact`, `calc_check_digit` |
| [`me.iban`](src/me/iban.blood) | Montenegro IBAN (International Bank Account Number) | `compact`, `format` |
| [`me.pib`](src/me/pib.blood) | PIB (Poreski Identifikacioni Broj, Montenegro tax number) | `compact`, `calc_check_digit`, `format` |
| [`meid`](src/meid.blood) | MEID (Mobile Equipment Identifier) | `calc_check_digit`, `compact`, `format`, `to_binary`, `to_pseudo_esn`, `as_hex` |
| [`mk.edb`](src/mk/edb.blood) | ЕДБ (Едниствен Даночен Број, North Macedonia tax number) | `compact`, `calc_check_digit`, `format` |
| [`mt.vat`](src/mt/vat.blood) | VAT (Maltese VAT number) | `compact`, `checksum` |
| [`mu.nid`](src/mu/nid.blood) | ID number (Mauritian national identifier) | `compact`, `calc_check_digit` |
| [`mx.curp`](src/mx/curp.blood) | CURP (Clave Única de Registro de Población, Mexican personal ID) | `compact`, `get_birth_date`, `get_gender`, `calc_check_digit` |
| [`mx.rfc`](src/mx/rfc.blood) | RFC (Registro Federal de Contribuyentes, Mexican tax number) | `compact`, `calc_check_digit`, `format` |
| [`my.nric`](src/my/nric.blood) | NRIC No. (Malaysian National Registration Identity Card Number) | `compact`, `get_birth_date`, `get_birth_place`, `format` |
| [`mz.nuit`](src/mz/nuit.blood) | NUIT (Número Único de Identificação Tributaria, Mozambique tax number) | `compact`, `calc_check_digit`, `format` |
| [`nl.brin`](src/nl/brin.blood) | BRIN number (the Dutch school identification number) | `compact` |
| [`nl.bsn`](src/nl/bsn.blood) | BSN (Burgerservicenummer, the Dutch citizen identification number) | `compact`, `checksum`, `format` |
| [`nl.btw`](src/nl/btw.blood) | Btw-identificatienummer (Omzetbelastingnummer, the Dutch VAT number) | `compact` |
| [`nl.identiteitskaartnummer`](src/nl/identiteitskaartnummer.blood) | Identiteitskaartnummer, Paspoortnummer (the Dutch passport number) | `compact` |
| [`nl.onderwijsnummer`](src/nl/onderwijsnummer.blood) | Onderwijsnummer (the Dutch student identification number) | `compact` |
| [`nl.postcode`](src/nl/postcode.blood) | Postcode (the Dutch postal code) | `compact` |
| [`no.fodselsnummer`](src/no/fodselsnummer.blood) | Fødselsnummer (Norwegian birth number, the national identity number) | `compact`, `calc_check_digit1`, `calc_check_digit2`, `get_gender`, `get_birth_date`, `format` |
| [`no.iban`](src/no/iban.blood) | Norwegian IBAN (International Bank Account Number) | `to_kontonr`, `compact`, `format` |
| [`no.kontonr`](src/no/kontonr.blood) | Konto nr. (Norwegian bank account number) | `compact`, `to_iban`, `format` |
| [`no.mva`](src/no/mva.blood) | MVA (Merverdiavgift, Norwegian VAT number) | `compact`, `format` |
| [`no.orgnr`](src/no/orgnr.blood) | Orgnr (Organisasjonsnummer, Norwegian organisation number) | `compact`, `checksum`, `format` |
| [`nz.bankaccount`](src/nz/bankaccount.blood) | New Zealand bank account number | `compact`, `info`, `format` |
| [`nz.ird`](src/nz/ird.blood) | IRD number (New Zealand Inland Revenue Department (Te Tari Tāke) number) | `compact`, `calc_check_digit`, `format` |
| [`om.vat`](src/om/vat.blood) | VAT (Oman value added tax number) | `compact`, `calc_check_digit` |
| [`pe.cui`](src/pe/cui.blood) | CUI (Cédula Única de Identidad, Peruvian identity number) | `compact`, `calc_check_digits`, `to_ruc` |
| [`pe.ruc`](src/pe/ruc.blood) | RUC (Registro Único de Contribuyentes, Peruvian company tax number) | `compact`, `calc_check_digit`, `to_dni` |
| [`pk.cnic`](src/pk/cnic.blood) | CNIC number (Pakistani Computerised National Identity Card number) | `compact`, `get_gender`, `get_province`, `format` |
| [`pl.nip`](src/pl/nip.blood) | NIP (Numer Identyfikacji Podatkowej, Polish VAT number) | `compact`, `checksum`, `format` |
| [`pl.pesel`](src/pl/pesel.blood) | PESEL (Polish national identification number) | `compact`, `get_birth_date`, `get_gender`, `calc_check_digit` |
| [`pl.regon`](src/pl/regon.blood) | REGON (Rejestr Gospodarki Narodowej, Polish register of economic units) | `compact`, `calc_check_digit` |
| [`pt.cc`](src/pt/cc.blood) | CC (Número de Cartão de Cidadão, Portuguese Identity number) | `compact`, `calc_check_digit`, `format` |
| [`pt.nif`](src/pt/nif.blood) | NIF (Número de identificação fiscal, Portuguese VAT number) | `compact`, `calc_check_digit` |
| [`py.ruc`](src/py/ruc.blood) | RUC number (Registro Único de Contribuyentes, Paraguay tax number) | `compact`, `calc_check_digit`, `format` |
| [`ro.cf`](src/ro/cf.blood) | CF (Cod de înregistrare în scopuri de TVA, Romanian VAT number) | `compact`, `calc_check_digit` |
| [`ro.cnp`](src/ro/cnp.blood) | CNP (Cod Numeric Personal, Romanian Numerical Personal Code) | `compact`, `calc_check_digit`, `get_birth_date`, `get_county` |
| [`ro.cui`](src/ro/cui.blood) | CUI or CIF (Codul Unic de Înregistrare, Romanian company identifier) | `compact`, `calc_check_digit` |
| [`ro.onrc`](src/ro/onrc.blood) | ONRC (Ordine din Registrul Comerţului, Romanian Trade Register identifier) | `compact` |
| [`rs.pib`](src/rs/pib.blood) | PIB (Poreski Identifikacioni Broj, Serbian tax identification number) | `compact` |
| [`ru.inn`](src/ru/inn.blood) | ИНН (Идентификационный номер налогоплательщика, Russian tax identifier) | `compact`, `calc_company_check_digit`, `calc_personal_check_digits` |
| [`ru.ogrn`](src/ru/ogrn.blood) | ОГРН, OGRN, PSRN, ОГРНИП, OGRNIP (Russian Primary State Registration Number) | `compact`, `calc_check_digit` |
| [`se.orgnr`](src/se/orgnr.blood) | Orgnr (Organisationsnummer, Swedish company number) | `compact`, `format` |
| [`se.personnummer`](src/se/personnummer.blood) | Personnummer (Swedish personal identity number) | `compact`, `get_birth_date`, `get_gender`, `format` |
| [`se.postnummer`](src/se/postnummer.blood) | Postcode (the Swedish postal code) | `compact`, `format` |
| [`se.vat`](src/se/vat.blood) | VAT (Moms, Mervärdesskatt, Swedish VAT number) | `compact` |
| [`sg.uen`](src/sg/uen.blood) | UEN (Singapore's Unique Entity Number) | `compact`, `calc_business_check_digit`, `calc_local_company_check_digit`, `calc_other_check_digit`, `format` |
| [`si.ddv`](src/si/ddv.blood) | ID za DDV (Davčna številka, Slovenian VAT number) | `compact`, `calc_check_digit` |
| [`si.emso`](src/si/emso.blood) | Enotna matična številka občana (Unique Master Citizen Number) | `compact`, `calc_check_digit`, `get_birth_date`, `get_gender`, `get_region`, `format` |
| [`si.maticna`](src/si/maticna.blood) | Matična številka poslovnega registra (Corporate Registration Number) | `compact`, `calc_check_digit` |
| [`sk.dph`](src/sk/dph.blood) | IČ DPH (IČ pre daň z pridanej hodnoty, Slovak VAT number) | `compact`, `checksum` |
| [`sk.ico`](src/sk/ico.blood) | IČO (Identifikačné číslo organizácie, Slovak organisation identifier) | `calc_check_digit`, `compact` |
| [`sk.rc`](src/sk/rc.blood) | RČ (Rodné číslo, the Slovak birth number) | `compact`, `format` |
| [`sm.coe`](src/sm/coe.blood) | COE (Codice operatore economico, San Marino national tax number) | `compact` |
| [`sn.ninea`](src/sn/ninea.blood) | NINEA (Numéro d'Identification Nationale des Entreprises et Associations, Senegal tax number) | `compact`, `format` |
| [`sv.nit`](src/sv/nit.blood) | NIT (Número de Identificación Tributaria, El Salvador tax number) | `compact`, `calc_check_digit`, `format` |
| [`th.moa`](src/th/moa.blood) | MOA (Thailand Memorandum of Association Number) | `compact`, `format`, `calc_check_digit` |
| [`th.pin`](src/th/pin.blood) | PIN (Thailand Personal Identification Number) | `compact`, `calc_check_digit`, `format` |
| [`th.tin`](src/th/tin.blood) | TIN (Thailand Taxpayer Identification Number) | `compact`, `tin_type`, `format` |
| [`tn.mf`](src/tn/mf.blood) | MF (Matricule Fiscal, Tunisia tax number) | `compact`, `format` |
| [`tr.tckimlik`](src/tr/tckimlik.blood) | T.C. Kimlik No. (Turkish personal identification number) | `compact`, `calc_check_digits` |
| [`tr.vkn`](src/tr/vkn.blood) | VKN (Vergi Kimlik Numarası, Turkish tax identification number) | `compact`, `calc_check_digit` |
| [`tw.ubn`](src/tw/ubn.blood) | UBN (Unified Business Number, 統一編號, Taiwanese tax number) | `compact`, `calc_checksum`, `format` |
| [`ua.edrpou`](src/ua/edrpou.blood) | ЄДРПОУ, EDRPOU (Identifier for enterprises and organizations in Ukraine) | `compact`, `calc_check_digit`, `format` |
| [`ua.rntrc`](src/ua/rntrc.blood) | РНОКПП, RNTRC (Individual taxpayer registration number in Ukraine) | `compact`, `calc_check_digit`, `format` |
| [`upi`](src/upi.blood) | UPI (ISO 4914 Unique Product Identifier) | `compact`, `calc_check_digit` |
| [`us.atin`](src/us/atin.blood) | ATIN (U.S. Adoption Taxpayer Identification Number) | `compact`, `format` |
| [`us.ein`](src/us/ein.blood) | EIN (U.S. Employer Identification Number) | `compact`, `get_campus`, `format` |
| [`us.itin`](src/us/itin.blood) | ITIN (U.S. Individual Taxpayer Identification Number) | `compact`, `format` |
| [`us.ptin`](src/us/ptin.blood) | PTIN (U.S. Preparer Tax Identification Number) | `compact` |
| [`us.rtn`](src/us/rtn.blood) | RTN (Routing transport number) | `compact`, `calc_check_digit` |
| [`us.ssn`](src/us/ssn.blood) | SSN (U.S. Social Security Number) | `compact`, `format` |
| [`us.tin`](src/us/tin.blood) | TIN (U.S. Taxpayer Identification Number) | `compact`, `guess_type`, `format` |
| [`uy.rut`](src/uy/rut.blood) | RUT (Registro Único Tributario, Uruguay tax number) | `compact`, `calc_check_digit`, `format` |
| [`vatin`](src/vatin.blood) | VATIN (International value added tax identification number) | `compact` |
| [`ve.rif`](src/ve/rif.blood) | RIF (Registro de Identificación Fiscal, Venezuelan VAT number) | `compact`, `calc_check_digit` |
| [`verhoeff`](src/verhoeff.blood) | The Verhoeff algorithm | `checksum`, `calc_check_digit` |
| [`vn.mst`](src/vn/mst.blood) | MST (Mã số thuế, Vietnam tax number) | `compact`, `calc_check_digit`, `format` |
| [`za.idnr`](src/za/idnr.blood) | ID number (South African Identity Document number) | `compact`, `get_birth_date`, `get_gender`, `get_citizenship`, `format` |
| [`za.tin`](src/za/tin.blood) | TIN (South African Tax Identification Number) | `compact`, `format` |
