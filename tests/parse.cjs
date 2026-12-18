const parser=require('@microsoft/powerquery-parser'),fs=require('fs');
(async()=>{for(const t of JSON.parse(fs.readFileSync('powerbi/Loom.SemanticModel/model.bim')).model.tables){
 const m=t.partitions[0].source.expression.join('\n');
 const r=await parser.TaskUtils.tryLexParse(parser.DefaultSettings,m);
 parser.TaskUtils.assertIsParseStageOk(r);
 console.log(t.name,'M parse OK');
}})();
