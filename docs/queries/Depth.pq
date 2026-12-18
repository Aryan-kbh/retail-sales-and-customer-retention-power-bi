let
    Encoded = Text.Combine({
        "W1siMSBkYXkiLCIxIl0sWyIyIGRheXMiLCIyIl0sWyIzKyBkYXlzIiwiMyJdXQ=="
    }),
    Rows = Json.Document(Binary.FromText(Encoded, BinaryEncoding.Base64)),
    Source = Table.FromRows(Rows, {"Depth", "Position"}),
    Typed = Table.TransformColumnTypes(Source, {{"Depth", type text}, {"Position", Int64.Type}}, "en-GB")
in
    Typed