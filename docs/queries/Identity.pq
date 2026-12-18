let
    Encoded = Text.Combine({
        "W1siSWRlbnRpZmllZCIsIjEiXSxbIlVubGlua2VkIiwiMiJdXQ=="
    }),
    Rows = Json.Document(Binary.FromText(Encoded, BinaryEncoding.Base64)),
    Source = Table.FromRows(Rows, {"Identity", "Position"}),
    Typed = Table.TransformColumnTypes(Source, {{"Identity", type text}, {"Position", Int64.Type}}, "en-GB")
in
    Typed