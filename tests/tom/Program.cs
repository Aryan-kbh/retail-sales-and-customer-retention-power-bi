using System;
using System.IO;
using Microsoft.AnalysisServices.Tabular;
var model = JsonSerializer.DeserializeDatabase(File.ReadAllText(args[0]));
Console.WriteLine("Microsoft TOM loaded " + model.Model.Tables.Count + " tables and "+model.Model.Relationships.Count+" relationships");
TmdlSerializer.SerializeDatabaseToFolder(model,args[1]);
var roundtrip = TmdlSerializer.DeserializeDatabaseFromFolder(args[1]);
Console.WriteLine("TMDL round trip "+roundtrip.Model.Tables.Count);
