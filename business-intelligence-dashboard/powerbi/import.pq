// Im Power Query Editor als leere Abfrage einfügen. Pfad anpassen.
let
    Source = Csv.Document(File.Contents("C:/portfolio/data/sales.csv"),[Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers,{{"order_id", type text},{"date", type date},{"region", type text},{"category", type text},{"product", type text},{"customer_id", type text},{"quantity", Int64.Type},{"unit_price_cents", Int64.Type},{"unit_cost_cents", Int64.Type},{"discount_bps", Int64.Type}},"en-US")
in Types
