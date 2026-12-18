let
    Encoded = Text.Combine({
        "W1siQXVzdHJhbGlhIiwiMSJdLFsiRnJhbmNlIiwiMiJdLFsiR2VybWFueSIsIjMiXSxbIklyZWxhbmQiLCI0Il0sWyJOZXRoZXJsYW5kcyIsIjUiXSxbIk90aGVyIiwiNiJdLFsiVUsiLCI3Il1d"
    }),
    Rows = Json.Document(Binary.FromText(Encoded, BinaryEncoding.Base64)),
    Source = Table.FromRows(Rows, {"Market", "Position"}),
    Typed = Table.TransformColumnTypes(Source, {{"Market", type text}, {"Position", Int64.Type}}, "en-GB")
in
    Typed