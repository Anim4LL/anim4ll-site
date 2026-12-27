// Catálogo-modelo. Dados e valores fictícios para demonstração.
window.CATALOG_CONFIG = {
  id: "demo-materiais-v1",
  name: "Casa & Obra",
  subtitle: "Materiais de construção · catálogo demonstrativo",
  demo: true,
  whatsapp: "", // Configure o número real (DDI+DDD+número), sem símbolos.
  products: [
    {sku:"MAT-001",name:"Cimento 50 kg",category:"Construção",price:3590,unit:"saco",stock:28,min:10,location:"A-01",description:"Embalagem de 50 kg.",image:""},
    {sku:"MAT-002",name:"Argamassa 20 kg",category:"Construção",price:2490,unit:"saco",stock:6,min:10,location:"A-02",description:"Para revestimentos.",image:""},
    {sku:"MAT-003",name:"Tinta branca 3,6 L",category:"Pintura",price:6990,unit:"lata",stock:12,min:4,location:"B-01",description:"Tinta para demonstração.",image:""},
    {sku:"MAT-004",name:"Rolo de pintura 23 cm",category:"Pintura",price:1890,unit:"un",stock:0,min:3,location:"B-02",description:"Acessório de pintura.",image:""},
    {sku:"MAT-005",name:"Tubo PVC 25 mm",category:"Hidráulica",price:2190,unit:"barra",stock:17,min:5,location:"C-01",description:"Diâmetro nominal de 25 mm.",image:""},
    {sku:"MAT-006",name:"Joelho PVC 25 mm",category:"Hidráulica",price:390,unit:"un",stock:42,min:15,location:"C-02",description:"Conexão de 90 graus.",image:""},
    {sku:"MAT-007",name:"Trena 5 m",category:"Ferramentas",price:2990,unit:"un",stock:3,min:4,location:"D-01",description:"Medição de comprimento.",image:""},
    {sku:"MAT-008",name:"Kit de ferramentas",category:"Ferramentas",price:null,unit:"kit",stock:5,min:2,location:"D-02",description:"Valor sob consulta.",image:""}
  ]
};