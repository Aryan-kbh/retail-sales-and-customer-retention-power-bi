let
    Encoded = Text.Combine({
        "W1siVW5kZXIgMzAlIiwiMSJdLFsiMzAgdG8gPDUwJSIsIjIiXSxbIjUwIHRvIDw3MCUiLCIzIl0sWyI3MCUgb3IgbW9yZSIsIjQiXV0="
    }),
    Rows = Json.Document(Binary.FromText(Encoded, BinaryEncoding.Base64)),
    Source = Table.FromRows(Rows, {"Band", "Position"}),
    Typed = Table.TransformColumnTypes(Source, {{"Band", type text}, {"Position", Int64.Type}}, "en-GB")
in
    Typed