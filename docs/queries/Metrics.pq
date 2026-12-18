let
    Encoded = Text.Combine({
        "W1siMSJdXQ=="
    }),
    Rows = Json.Document(Binary.FromText(Encoded, BinaryEncoding.Base64)),
    Source = Table.FromRows(Rows, {"Marker"}),
    Typed = Table.TransformColumnTypes(Source, {{"Marker", Int64.Type}}, "en-GB")
in
    Typed