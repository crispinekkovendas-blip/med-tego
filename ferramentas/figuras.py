# -*- coding: utf-8 -*-
"""Figuras do banco: uma imagem por questão, do Wikimedia Commons, com
licença aceita (CC0, domínio público, CC BY, CC BY-SA).

  python ferramentas/figuras.py candidatos            # busca CONSULTAS; grava figuras/candidatos.json
  python ferramentas/figuras.py candidatos2..4        # rodadas extras (CONSULTAS2..4) para os ids que ficaram mal
  python ferramentas/figuras.py escolher              # 1ª candidata por questão → figuras/escolhas.json (ponto de partida)
  python ferramentas/figuras.py baixar [id ...]       # baixa as escolhas para figuras/<id>.jpg
  python ferramentas/figuras.py folha [id ...]        # folhas de contato figuras/_folha-N.png, para olhar as escolhas
  python ferramentas/figuras.py trocar <id> "File:X"  # troca a escolha de uma questão e rebaixa
  python ferramentas/figuras.py gerar                 # figuras/figuras.json + figuras/FONTES.md a partir do que foi baixado

O caminho feito: candidatos → (rodadas extras) → escolhas.json ajustado à mão
(cada imagem foi olhada numa folha de contato) → baixar → gerar. A legenda de
cada figura é escrita à mão em ferramentas/legendas.js; montar.js junta
figuras.json + legendas.js à questão pelo id. CONSULTAS: por id do banco, as
buscas em inglês (o Commons responde melhor), da mais específica à mais
genérica."""
import io, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import commons

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PASTA = os.path.join(RAIZ, "figuras")
CANDIDATOS = os.path.join(PASTA, "candidatos.json")
ESCOLHAS = os.path.join(PASTA, "escolhas.json")

CONSULTAS = {
  # Obstetrícia — TEGO Obstetrícia 2025: obst01–obst50 = questões 1, 2, 4, 5, 6, 9, 10, 12, 13, 15, 16, 17, 18, 20, 22, 23, 24, 25, 26, 27, 28, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 57, 58, 59, 60
  "obst01": ["monochorionic diamniotic twin pregnancy ultrasound", "twin pregnancy ultrasound", "twins ultrasound"],
  "obst02": ["Toxoplasma gondii tachyzoites", "congenital toxoplasmosis intracranial calcification", "Toxoplasma gondii"],
  "obst03": ["acute pulmonary edema chest x-ray", "pulmonary edema radiograph", "pulmonary edema"],
  "obst04": ["hepatitis B virus", "tenofovir tablets", "hepatitis B"],
  "obst05": ["Bakri balloon", "intrauterine balloon tamponade", "postpartum hemorrhage uterus"],
  "obst06": ["Kielland forceps", "obstetric forceps", "forceps delivery"],
  "obst07": ["schistocytes blood smear", "peripheral blood smear fragmented red cells", "HELLP syndrome"],
  "obst08": ["genital herpes lesions", "herpes simplex virus", "herpes labialis vesicles"],
  "obst09": ["Wernicke encephalopathy MRI", "thiamine", "hyperemesis gravidarum"],
  "obst10": ["breastfeeding newborn latch", "breastfeeding", "lactation"],
  "obst11": ["Graves disease goiter", "propylthiouracil", "thyroid gland"],
  "obst12": ["omphalocele newborn", "omphalocele", "gastroschisis"],
  "obst13": ["placenta histology villi", "chorangiosis", "placental villi microscopy"],
  "obst14": ["umbilical artery doppler ultrasound", "fetal growth restriction ultrasound", "doppler ultrasound pregnancy"],
  "obst15": ["sickle cells blood smear", "hemoglobin electrophoresis", "sickle cell disease"],
  "obst16": ["respiratory syncytial virus", "RSV electron micrograph", "vaccination pregnant woman"],
  "obst17": ["Treponema pallidum dark field", "VDRL test", "syphilis serology"],
  "obst18": ["blood pressure measurement sphygmomanometer", "blood pressure cuff arm", "sphygmomanometer"],
  "obst19": ["Plasmodium falciparum gametocyte", "malaria blood smear", "Anopheles mosquito"],
  "obst20": ["HTLV-1 virus", "human T-lymphotropic virus", "retrovirus electron micrograph"],
  "obst21": ["breech birth", "breech presentation", "frank breech"],
  "obst22": ["pregnant teenager", "hospital consultation adolescent", "pregnancy test"],
  "obst23": ["chorioamnionitis histology", "preterm labor", "amniotic membranes"],
  "obst24": ["fetal circulation diagram", "ductus venosus", "fetal circulation"],
  "obst25": ["cervical length transvaginal ultrasound", "cervical cerclage", "cervix ultrasound"],
  "obst26": ["cesarean scar pregnancy ultrasound", "ectopic pregnancy ultrasound", "methotrexate"],
  "obst27": ["cesarean section incision uterus", "classical cesarean section", "cesarean section"],
  "obst28": ["dengue virus", "Aedes aegypti", "dengue rash"],
  "obst29": ["surgical sponge count", "retained surgical sponge x-ray", "gossypiboma"],
  "obst30": ["middle cerebral artery doppler fetal", "cordocentesis", "Rh disease"],
  "obst31": ["pulmonary embolism CT angiography", "enoxaparin syringe", "pulmonary embolism"],
  "obst32": ["cervical cerclage", "McDonald cerclage", "cervical insufficiency"],
  "obst33": ["lupus anticoagulant test", "antiphospholipid syndrome", "aspirin tablets"],
  "obst34": ["magnesium sulfate injection", "intramuscular injection gluteal", "magnesium sulfate"],
  "obst35": ["postpartum depression", "sertraline tablets", "mother and newborn sad"],
  "obst36": ["mitral valve prolapse echocardiogram", "mitral valve", "heart valves anatomy"],
  "obst37": ["hemorrhagic shock", "blood transfusion bag", "postpartum hemorrhage"],
  "obst38": ["misoprostol tablets", "manual vacuum aspiration", "misoprostol"],
  "obst39": ["external cephalic version", "breech presentation ultrasound", "breech presentation"],
  "obst40": ["monochorionic twins ultrasound T sign", "twin pregnancy ultrasound", "monochorionic twins"],
  "obst41": ["B-Lynch suture", "uterine compression suture", "uterus surgery"],
  "obst42": ["cardiotocography early deceleration", "cardiotocography", "CTG trace"],
  "obst43": ["Ogilvie syndrome abdominal x-ray", "colonic pseudo-obstruction", "abdominal x-ray distended colon"],
  "obst44": ["tranexamic acid", "tranexamic acid ampoule", "postpartum hemorrhage"],
  "obst45": ["placenta accreta", "placenta accreta ultrasound", "hysterectomy specimen"],
  "obst46": ["vacuum extractor", "ventouse delivery", "Kiwi vacuum"],
  "obst47": ["phenytoin", "levetiracetam tablets", "EEG seizure"],
  "obst48": ["thyroid storm", "Graves ophthalmopathy exophthalmos", "propylthiouracil"],
  "obst49": ["hydralazine", "hydralazine injection", "blood pressure monitor"],
  "obst50": ["ductus venosus doppler", "fetal growth restriction", "umbilical artery doppler absent end diastolic flow"],
  # Ginecologia — gine01–gine29 = Ginecologia 2025 nº 1, 2, 5, 7, 10, 11, 12, 13, 14, 19, 21, 22, 29, 31, 32, 33, 34, 37, 39, 42, 43, 44, 46, 48, 49, 54, 57, 58, 60;
  # gine30–gine50 = Ginecologia 2022 nº 2, 8, 14, 17, 19, 22, 23, 24, 25, 27, 28, 29, 30, 31, 44, 50, 51, 52, 53, 59, 60
  "gine01": ["Escherichia coli bacteria", "urinary tract infection diagram", "vaginal estrogen cream"],
  "gine02": ["surgical suture Vicryl", "absorbable suture", "surgical suture needle"],
  "gine03": ["pelvic floor muscles anatomy", "urodynamic study", "Kegel exercise"],
  "gine04": ["vulva anatomy vestibule", "lidocaine gel", "vulvar vestibule"],
  "gine05": ["condyloma acuminatum", "human papillomavirus", "genital warts"],
  "gine06": ["abdominal x-ray dilated bowel loops", "paralytic ileus x-ray", "intravenous fluids bag"],
  "gine07": ["patient safety checklist", "copper intrauterine device", "hospital checklist"],
  "gine08": ["necrotizing fasciitis", "necrotizing fasciitis leg", "surgical debridement"],
  "gine09": ["combined oral contraceptive pill pack", "oral contraceptive pills", "ethinylestradiol"],
  "gine10": ["endometritis histology", "intravenous antibiotic", "uterus anatomy diagram"],
  "gine11": ["cystoscopy", "cystoscope", "bladder cystoscopy image"],
  "gine12": ["vaginal dilators", "vaginismus", "pelvic floor physiotherapy"],
  "gine13": ["endometriosis laparoscopy", "endometriosis", "endometriosis lesions"],
  "gine14": ["laparoscopy trocar insertion", "Veress needle", "laparoscopy abdomen"],
  "gine15": ["menstrual cycle calendar", "premenstrual syndrome", "woman headache"],
  "gine16": ["vaginal pessary ring", "pessary", "pelvic organ prolapse"],
  "gine17": ["uterus ligaments anatomy", "female pelvis anatomy uterosacral", "pelvic ligaments"],
  "gine18": ["uterus didelphys", "Müllerian duct anomalies diagram", "uterine malformation"],
  "gine19": ["retained surgical sponge CT", "gossypiboma", "surgical sponge"],
  "gine20": ["urethral prolapse", "female urethra anatomy", "pediatric examination child doctor"],
  "gine21": ["endometrial polyp hysteroscopy", "hysteroscopy", "submucous fibroid"],
  "gine22": ["pyelonephritis", "kidney anatomy", "pyelonephritis CT"],
  "gine23": ["Gardnerella vaginalis", "clue cells", "bacterial vaginosis"],
  "gine24": ["uterine fibroid ultrasound", "leiomyoma uterus", "hysterectomy specimen fibroids"],
  "gine25": ["secondary syphilis palms", "lumbar puncture", "Treponema pallidum"],
  "gine26": ["clue cell gram stain", "Gram stain bacterial vaginosis", "metronidazole tablets"],
  "gine27": ["sacrospinous ligament anatomy", "pelvic organ prolapse surgery", "sacrospinous fixation"],
  "gine28": ["clue cells wet mount", "bacterial vaginosis microscopy", "vaginal wet mount"],
  "gine29": ["acyclovir tablets", "post-exposure prophylaxis HIV", "emergency contraception"],
  "gine30": ["Müllerian ducts embryology", "embryo development genital ducts", "anti-Müllerian hormone"],
  "gine31": ["uterine fibroids diagram", "leiomyoma", "uterus fibroid types"],
  "gine32": ["Mayer-Rokitansky-Küster-Hauser", "vaginal agenesis", "uterus anatomy"],
  "gine33": ["von Willebrand factor", "coagulation cascade", "blood coagulation test"],
  "gine34": ["adenomyosis ultrasound", "adenomyosis", "adenomyosis MRI"],
  "gine35": ["VDRL test", "syphilis serology", "Treponema pallidum"],
  "gine36": ["condylomata lata", "secondary syphilis", "benzathine penicillin"],
  "gine37": ["genital herpes", "herpes simplex virus electron micrograph", "acyclovir tablets"],
  "gine38": ["Neisseria gonorrhoeae gram stain", "gonorrhea", "ceftriaxone vial"],
  "gine39": ["pelvic inflammatory disease", "salpingitis", "fallopian tube anatomy"],
  "gine40": ["tubo-ovarian abscess ultrasound", "intrauterine device", "copper IUD"],
  "gine41": ["mirabegron", "overactive bladder", "urinary bladder anatomy"],
  "gine42": ["levonorgestrel intrauterine system", "Mirena IUD", "hormonal IUD"],
  "gine43": ["endometriosis MRI", "deep endometriosis", "MRI pelvis"],
  "gine44": ["lichen sclerosus", "lichen sclerosus vulva", "clobetasol"],
  "gine45": ["pelvic floor anatomy DeLancey", "vaginal hysterectomy", "pelvic organ prolapse diagram"],
  "gine46": ["cefazolin vial", "cefazolin", "antibiotic prophylaxis surgery"],
  "gine47": ["cystoscopy ureteral orifice", "ureter anatomy", "cystoscopy"],
  "gine48": ["hysteroscopy", "hysteroscope", "uterine perforation"],
  "gine49": ["hemorrhagic ovarian cyst ultrasound", "ovarian cyst", "laparoscopy ovary"],
  "gine50": ["telemedicine consultation", "informed consent form", "telemedicine"],
  # Reprodução — repro01–repro19 = Ginecologia 2025 nº 3, 4, 15, 16, 17, 20, 25, 26, 27, 30, 35, 36, 38, 41, 50, 52, 53, 55, 56;
  # repro20–repro38 = Ginecologia 2022 nº 1, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 20, 26, 32, 33, 34, 38, 39, 57; repro39 = Obstetrícia 2025 nº 41; repro40 = Obstetrícia 2022 nº 58
  "repro01": ["progestogen only pill blister", "breastfeeding mother infant", "contraceptive pills blister"],
  "repro02": ["antral follicles ovary ultrasound", "ovary histology follicles", "blood sample tubes laboratory"],
  "repro03": ["etonogestrel implant", "contraceptive implant arm", "blood pressure measurement"],
  "repro04": ["polycystic ovary ultrasound", "letrozole tablets", "polycystic ovary syndrome"],
  "repro05": ["gallstones gallbladder specimen", "gallbladder stones", "cholecystectomy laparoscopic"],
  "repro06": ["hypothalamic pituitary ovarian axis", "ovary primordial follicles histology", "hot flash woman"],
  "repro07": ["osteoclast bone resorption", "osteoporosis trabecular bone", "osteoporosis bone micrograph"],
  "repro08": ["testosterone cypionate vial", "testosterone injection vial", "transgender pride flag"],
  "repro09": ["alendronate tablets", "distal radius fracture x-ray", "osteoporosis hip x-ray"],
  "repro10": ["menstrual cycle diagram endometrium", "proliferative endometrium histology", "secretory endometrium histology"],
  "repro11": ["bicornuate uterus ultrasound", "bicornuate uterus", "liver cirrhosis gross"],
  "repro12": ["woman smoking cigarette", "cigarette smoke", "oral contraceptive pills"],
  "repro13": ["copper intrauterine device", "copper IUD T 380", "intrauterine device"],
  "repro14": ["cervical ectropion", "cervix speculum examination photograph", "cervical ectropion colposcopy"],
  "repro15": ["intrauterine device insertion", "IUD insertion illustration", "copper intrauterine device"],
  "repro16": ["contraceptive implant insertion arm", "Implanon insertion", "etonogestrel implant"],
  "repro17": ["female marathon runner", "woman athlete running track", "leptin hormone structure"],
  "repro18": ["mammography machine", "mammogram examination", "colonoscopy procedure"],
  "repro19": ["androgen receptor structure", "androgen insensitivity syndrome", "karyotype 46 XY"],
  "repro21": ["levonorgestrel emergency contraception", "emergency contraceptive pill", "levonorgestrel tablets"],
  "repro22": ["fibrous dysplasia skull x-ray", "cafe au lait spot skin", "fibrous dysplasia bone"],
  "repro23": ["oral glucose tolerance test", "blood glucose meter", "woman walking exercise park"],
  "repro24": ["fluoxetine capsules", "fluoxetine", "antidepressant capsules"],
  "repro25": ["gonadotropin releasing hormone structure", "hand x-ray bone age child", "pituitary gland anatomy"],
  "repro26": ["polycystic ovary ultrasound", "hirsutism face", "combined oral contraceptive pill pack"],
  "repro27": ["migraine aura scintillating scotoma", "migraine aura", "ischemic stroke MRI"],
  "repro28": ["deep vein thrombosis leg", "deep vein thrombosis ultrasound", "copper intrauterine device"],
  "repro29": ["Nexplanon implant", "contraceptive implant", "teenage girl doctor consultation"],
  "repro30": ["copper IUD x-ray pelvis", "intrauterine device", "chemotherapy infusion"],
  "repro31": ["oocyte cryopreservation", "liquid nitrogen cryopreservation tank", "human oocyte microscope"],
  "repro32": ["spironolactone tablets", "spironolactone", "hirsutism"],
  "repro33": ["hydrosalpinx hysterosalpingography", "hysterosalpingography", "Chlamydia trachomatis inclusion"],
  "repro34": ["estradiol transdermal patch", "hormone replacement therapy patch", "estradiol patch skin"],
  "repro35": ["osteoporosis vertebral compression fracture x-ray", "osteoporotic bone", "woman smoking"],
  "repro36": ["gabapentin capsules", "gabapentin", "menopause hot flash"],
  "repro37": ["hydrosalpinx laparoscopy", "hydrosalpinx ultrasound", "salpingectomy laparoscopic"],
  "repro38": ["estradiol valerate ampoule", "estradiol tablets", "transgender woman portrait"],
  "repro39": ["intracytoplasmic sperm injection", "embryo transfer IVF", "IVF laboratory embryologist"],
  "repro20": ["cesarean section surgery uterus", "caesarean section operation", "copper intrauterine device"],
  "repro40": ["tubal ligation illustration", "tubal ligation", "fallopian tube anatomy"],
  "onco01": ["levonorgestrel intrauterine system", "hysteroscopy endometrial polyp", "endometrial hyperplasia histology"],
  "onco02": ["loop electrosurgical excision procedure cervix", "cervical conization specimen", "colposcopy examination cervix"],
  "onco03": ["radical trachelectomy", "cervical cancer stages diagram", "uterus cervix anatomy illustration"],
  "onco04": ["CO2 laser surgery gynecology", "vaginal intraepithelial neoplasia", "carbon dioxide laser medical"],
  "onco05": ["colposcopy invasive cervical cancer", "colposcope examination", "squamous cell carcinoma cervix gross"],
  "onco06": ["radiotherapy linear accelerator patient", "cisplatin chemotherapy infusion", "first trimester pregnancy ultrasound"],
  "onco07": ["vaginal packing gauze", "surgical gauze roll", "cervical cancer stage IIIB diagram"],
  "onco08": ["tamoxifen tablets", "tamoxifen molecule structure", "hysteroscopy endometrial polyp"],
  "onco09": ["BRCA1 protein structure", "ovary fallopian tube anatomy", "laparoscopic salpingo-oophorectomy"],
  "onco10": ["HPV vaccine vial Gardasil", "HPV vaccination girl", "human papillomavirus capsid structure"],
  "onco11": ["Pap smear low grade squamous intraepithelial lesion", "koilocyte cytology", "cervical cytology microscope"],
  "onco12": ["high grade squamous intraepithelial lesion cytology", "electrosurgical loop excision", "LEEP electrosurgical unit"],
  "onco13": ["endometrial adenocarcinoma histology", "endometrial cancer stages diagram", "hysterectomy specimen endometrial carcinoma"],
  "onco14": ["serous cystadenocarcinoma ovary", "ovarian cancer ultrasound", "high grade serous carcinoma ovary histology"],
  "onco15": ["dysgerminoma histology", "dysgerminoma ovary gross", "ovarian germ cell tumor MRI"],
  # --- Mastologia (masto01–masto13): Ginecologia 2025, Obstetrícia 2025, Ginecologia 2022 ---
  "masto01": ["E-cadherin", "hereditary diffuse gastric cancer", "lobular carcinoma breast histology"],
  "masto02": ["breast conserving surgery", "sentinel lymph node biopsy breast", "mammography spiculated mass"],
  "masto03": ["phyllodes tumor histology", "phyllodes tumor", "phyllodes tumour breast"],
  "masto04": ["breast surgery operating room", "surgical hemostasis electrocautery", "Ginkgo biloba leaves"],
  "masto05": ["ductal carcinoma in situ histology", "DCIS histopathology", "breast microcalcifications mammography"],
  "masto06": ["intraductal papilloma ultrasound", "core needle biopsy breast ultrasound", "nipple discharge"],
  "masto07": ["breast abscess ultrasound", "lactational mastitis", "breast abscess"],
  "masto08": ["pregnant woman breast examination", "core needle biopsy", "chemotherapy infusion bag"],
  "masto09": ["breast cyst ultrasound", "fine needle aspiration breast", "simple breast cyst"],
  "masto10": ["intraductal papilloma histology", "intraductal papilloma", "bloody nipple discharge"],
  "masto11": ["periductal mastitis", "subareolar abscess", "squamous metaplasia histology"],
  "masto12": ["tamoxifen tablets", "tamoxifen", "selective estrogen receptor modulator"],
  "masto13": ["breast MRI", "breast magnetic resonance imaging", "breast implant MRI"],
  # --- Terceira edição (TEGO 2023, sessão 6): obst51–obst110, gine51–gine75, repro41–repro58, onco16–onco19, masto14–masto20 ---
  "obst51": ["informed consent form", "doctor consultation adolescent", "ultrasound pregnancy dating"],
  "obst52": ["herpes simplex virus electron micrograph", "aciclovir tablets", "genital herpes"],
  "obst53": ["breastfeeding newborn", "prolactin", "breastfeeding mother"],
  "obst54": ["breast engorgement", "hand expression breast milk", "nursing bra"],
  "obst55": ["Streptococcus pyogenes", "cesarean section scar", "surgical wound infection"],
  "obst56": ["glucometer", "blood glucose meter", "glucose tolerance test drink"],
  "obst57": ["Tdap vaccine", "vaccination pregnant woman", "Bordetella pertussis"],
  "obst58": ["hydatidiform mole ultrasound", "hydatidiform mole", "manual vacuum aspiration"],
  "obst59": ["maternal mortality ratio map", "maternal mortality", "hospital corridor"],
  "obst60": ["NPH insulin vial", "insulin pen", "insulin injection abdomen"],
  "obst61": ["levetiracetam", "folic acid tablets", "neural tube defect"],
  "obst62": ["pregnant woman face mask", "SARS-CoV-2", "pulse oximeter"],
  "obst63": ["early pregnancy ultrasound crown rump length", "missed abortion ultrasound", "transvaginal ultrasound embryo"],
  "obst64": ["chorionic villus histology", "placental villi", "placental barrier diagram"],
  "obst65": ["middle cerebral artery Doppler fetal", "fetal Doppler ultrasound", "Rh disease"],
  "obst66": ["ferrous sulfate tablets", "lactulose", "iron supplement"],
  "obst67": ["medical ethics", "hospital emergency room", "obstetric ward"],
  "obst68": ["ectopic pregnancy ultrasound", "methotrexate vial", "ectopic pregnancy"],
  "obst69": ["GLUT1 transporter", "syncytiotrophoblast", "placenta histology"],
  "obst70": ["carteira de trabalho", "maternity leave", "empregada doméstica"],
  "obst71": ["blood transfusion bag", "packed red blood cells", "postpartum hemorrhage"],
  "obst72": ["nitrofurantoin", "urine culture agar plate", "Escherichia coli culture"],
  "obst73": ["placenta percreta", "placenta accreta", "cesarean hysterectomy"],
  "obst74": ["methylergometrine", "ergometrine ampoule", "uterotonic"],
  "obst75": ["insulin infusion pump", "arterial blood gas", "diabetic ketoacidosis"],
  "obst76": ["placental abruption", "abruptio placentae", "amniotomy hook"],
  "obst77": ["chorioamnionitis histology", "magnesium sulfate ampoule", "gentamicin vial"],
  "obst78": ["Marfan syndrome aorta", "aortic root echocardiography", "Marfan syndrome"],
  "obst79": ["prothrombin", "enoxaparin syringe", "deep vein thrombosis leg"],
  "obst80": ["forest plot", "meta-analysis forest plot", "odds ratio"],
  "obst81": ["spina bifida ultrasound", "myelomeningocele", "neural tube closure"],
  "obst82": ["hepatitis B virus", "hepatitis B vaccine", "HBsAg test"],
  "obst83": ["Foley catheter balloon", "cervical ripening balloon", "Foley catheter"],
  "obst84": ["magnesium sulfate injection", "eclampsia", "patellar reflex"],
  "obst85": ["oxytocin infusion", "magnesium sulfate", "cervical dilation"],
  "obst86": ["hemoglobin electrophoresis", "beta thalassemia blood smear", "thalassemia minor smear"],
  "obst87": ["twin anemia polycythemia sequence placenta", "monochorionic twins placenta", "twin placenta injection"],
  "obst88": ["anal sphincter anatomy", "perineal tear", "polyglactin suture"],
  "obst89": ["cardiotocography late deceleration", "cardiotocograph machine", "fetal monitoring labor"],
  "obst90": ["Simpson forceps", "obstetric forceps", "forceps delivery"],
  "obst91": ["misoprostol 200 mcg tablet", "prostaglandin E1", "rupture of membranes"],
  "obst92": ["rheumatoid arthritis hands", "sulfasalazine", "methotrexate tablets"],
  "obst93": ["polycystic kidney fetus ultrasound", "autosomal recessive polycystic kidney disease", "oligohydramnios ultrasound"],
  "obst94": ["ductus venosus Doppler", "umbilical artery Doppler absent end diastolic flow", "fetal growth restriction Doppler"],
  "obst95": ["syphilis rapid test", "benzathine penicillin", "Treponema pallidum"],
  "obst96": ["Lovset maneuver", "breech delivery", "breech birth illustration"],
  "obst97": ["VDRL test", "syphilis serology", "nontreponemal test"],
  "obst98": ["dolutegravir", "antiretroviral tablets", "HIV virion"],
  "obst99": ["cefazolin vial", "surgical skin preparation chlorhexidine", "azithromycin"],
  "obst100": ["HELLP syndrome", "schistocytes blood smear", "platelet count"],
  "obst101": ["aspirin 100 mg tablets", "low dose aspirin", "preeclampsia"],
  "obst102": ["infusion pump", "oxytocin ampoule", "syringe pump"],
  "obst103": ["Toxoplasma gondii", "toxoplasmosis IgG avidity", "amniocentesis"],
  "obst104": ["hydrops fetalis ultrasound", "fetal hydrops", "middle cerebral artery Doppler"],
  "obst105": ["shoulder dystocia", "all fours position labor", "Gaskin maneuver"],
  "obst106": ["external cephalic version breech", "breech presentation ultrasound", "breech position fetus"],
  "obst107": ["nuchal translucency twins", "nuchal translucency ultrasound", "monochorionic diamniotic twins ultrasound"],
  "obst108": ["nonstress test", "cardiotocography", "biophysical profile ultrasound"],
  "obst109": ["sFlt-1 PlGF", "preeclampsia placenta", "endothelium"],
  "obst110": ["ampicillin vial", "misoprostol 200 mcg", "clinical thermometer fever"],
  "gine51": ["tranexamic acid tablets", "tranexamic acid", "heavy menstrual bleeding"],
  "gine52": ["endometrioma laparoscopy", "ovarian endometrioma ultrasound", "chocolate cyst"],
  "gine53": ["hysteroscopic myomectomy", "submucosal fibroid hysteroscopy", "hysteroscope"],
  "gine54": ["von Willebrand factor", "desmopressin", "platelet adhesion"],
  "gine55": ["anastomotic leak CT", "bowel anastomosis", "CT abdomen pneumoperitoneum"],
  "gine56": ["endometrium ultrasound thickened", "proliferative endometrium histology", "progesterone tablets"],
  "gine57": ["atrophic endometrium ultrasound", "thin endometrium ultrasound", "endometrial atrophy histology"],
  "gine58": ["Chlamydia trachomatis inclusion bodies", "Chlamydia trachomatis", "cervical swab"],
  "gine59": ["clue cells", "bacterial vaginosis microscopy", "Gardnerella vaginalis"],
  "gine60": ["Candida albicans hyphae microscopy", "fluconazole", "Candida albicans"],
  "gine61": ["Lactobacillus crispatus", "lactobacilli vaginal smear", "sodium bicarbonate"],
  "gine62": ["lichen sclerosus vulva", "lichen sclerosus", "clobetasol"],
  "gine63": ["genital herpes vesicles", "herpes simplex virus", "acyclovir"],
  "gine64": ["sacrocolpopexy", "vaginal vault prolapse", "Burch colposuspension"],
  "gine65": ["uterosacral ligament", "vaginal hysterectomy", "McCall culdoplasty"],
  "gine66": ["botulinum toxin vial", "cystoscopy bladder injection", "overactive bladder"],
  "gine67": ["POP-Q diagram", "rectocele", "pelvic organ prolapse quantification"],
  "gine68": ["ovarian torsion laparoscopy", "ovarian torsion", "adnexal torsion ultrasound"],
  "gine69": ["Gartner duct cyst", "mesonephric duct", "vaginal cyst MRI"],
  "gine70": ["intermittent pneumatic compression device", "sequential compression device", "compression stockings surgery"],
  "gine71": ["straight leg raise test", "sciatic nerve anatomy", "lumbar spine MRI disc herniation"],
  "gine72": ["pelvic inflammatory disease", "ceftriaxone vial", "doxycycline capsules"],
  "gine73": ["vaginal dilators", "pelvic floor physiotherapy", "pelvic floor muscles"],
  "gine74": ["Escherichia coli bacteria", "nitrofurantoin capsules", "urinary tract infection"],
  "gine75": ["preoperative carbohydrate drink", "operating room clock", "surgery preparation patient"],
  "repro41": ["metformin tablets", "polycystic ovary ultrasound", "acanthosis nigricans neck"],
  "repro42": ["adrenal gland anatomy", "21-hydroxylase steroidogenesis", "cosyntropin"],
  "repro43": ["varicose veins leg", "contraceptive patch", "varicose veins"],
  "repro44": ["menstrual cycle hormone graph", "inhibin", "ovarian follicle histology"],
  "repro45": ["surrogacy", "in vitro fertilization embryo transfer", "embryo transfer"],
  "repro46": ["female gymnast", "Tanner stages breast", "puberty growth chart"],
  "repro47": ["olfactory bulb MRI", "GnRH neurons", "menotropin"],
  "repro48": ["etonogestrel implant", "contraceptive implant insertion", "diabetic retinopathy fundus"],
  "repro49": ["acne vulgaris face", "combined oral contraceptive pill pack", "sex hormone binding globulin"],
  "repro50": ["lupus butterfly rash", "hydroxychloroquine", "antiphospholipid antibodies"],
  "repro51": ["lamotrigine tablets", "monthly injectable contraceptive", "drug interaction"],
  "repro52": ["transgender pride flag", "testosterone cypionate vial", "transgender man"],
  "repro53": ["karyotype 45,X Turner", "karyotype female", "premature ovarian insufficiency"],
  "repro54": ["progestogen only pill", "desogestrel", "contraceptive pill blister"],
  "repro55": ["copper IUD", "postplacental IUD insertion", "intrauterine device"],
  "repro56": ["androgen receptor", "androgen insensitivity syndrome", "testis histology"],
  "repro57": ["vaginal estrogen cream", "estriol cream", "vaginal atrophy"],
  "repro58": ["estradiol transdermal patch", "micronized progesterone capsules", "estradiol gel"],
  "onco16": ["endometrial biopsy pipelle", "endometrial cancer histology", "hysteroscopy endometrium"],
  "onco17": ["cervical conization", "adenocarcinoma in situ cervix histology", "cold knife cone"],
  "onco18": ["serous borderline tumor histology", "ovarian borderline tumor", "omentectomy"],
  "onco19": ["HPV vaccine", "Gardasil", "kidney transplant"],
  "masto14": ["mammogram benign calcifications", "mammography calcifications round", "mammogram"],
  "masto15": ["breast radiotherapy linear accelerator", "ductal carcinoma in situ histology", "radiation therapy breast"],
  "masto16": ["TP53 protein structure", "breast MRI", "pedigree chart cancer"],
  "masto17": ["stereotactic breast biopsy", "mammography microcalcifications pleomorphic", "vacuum assisted breast biopsy"],
  "masto18": ["fibroadenoma ultrasound", "fibroadenoma histology", "breast fibroadenoma"],
  "masto19": ["breast MRI", "mammography machine", "Li-Fraumeni"],
  "masto20": ["breast abscess ultrasound", "breast abscess aspiration", "lactational mastitis"],
  # --- Lote 2 (sessão 7): a reserva de 2025 e 2022 — obst111–obst175, gine76–gine79 ---
  "obst111": ["caesarean section operating room", "cesarean section surgery", "obstetric surgery team"],
  "obst112": ["bathroom scale", "weighing scale feet", "pregnant woman weighing"],
  "obst113": ["urine test strip ketones", "intravenous saline bag", "arterial blood gas analyzer"],
  "obst114": ["Roux-en-Y gastric bypass", "gastric bypass diagram", "bariatric surgery"],
  "obst115": ["Ascaris lumbricoides", "Ascaris lumbricoides egg", "mebendazole"],
  "obst116": ["scintillating scotoma", "visual migraine aura", "blood pressure measurement arm"],
  "obst117": ["placental villi diagram", "placenta structure diagram", "oxygen hemoglobin dissociation curve"],
  "obst118": ["fetal circulation diagram", "foramen ovale heart", "fetal circulation"],
  "obst119": ["lung volumes diagram", "spirometry lung volumes", "spirometer"],
  "obst120": ["cyanocobalamin", "vitamin B12", "vegan food"],
  "obst121": ["manual vacuum aspiration", "MVA syringe Ipas", "vacuum aspiration uterus"],
  "obst122": ["cervical cerclage", "McDonald cerclage", "cervical insufficiency"],
  "obst123": ["human karyotype", "balanced translocation chromosomes", "karyotype"],
  "obst124": ["methotrexate injection", "methotrexate", "salpingostomy"],
  "obst125": ["ruptured ectopic pregnancy", "tubal ectopic pregnancy surgery", "hemoperitoneum"],
  "obst126": ["hydatidiform mole histology", "molar pregnancy", "hydatidiform mole ultrasound"],
  "obst127": ["Giardia lamblia", "Giardia trophozoite", "metronidazole tablets"],
  "obst128": ["meningococcal vaccine", "Neisseria meningitidis", "meningococcal conjugate vaccine"],
  "obst129": ["pregnant woman running", "pregnant woman exercise", "pregnant jogger"],
  "obst130": ["thiamine", "thiamine vitamin B1", "intravenous infusion hospital"],
  "obst131": ["obstetrical forceps", "Simpson forceps", "forceps delivery"],
  "obst132": ["vacuum extractor", "Kiwi vacuum delivery", "ventouse delivery"],
  "obst133": ["oxytocin ampoule", "oxytocin", "Syntocinon"],
  "obst134": ["breech birth", "breech presentation", "breech delivery"],
  "obst135": ["partograph", "cervical dilation", "Friedman curve"],
  "obst136": ["anal sphincter anatomy", "perineum anatomy", "perineal tear"],
  "obst137": ["uterine rupture", "ruptured uterus", "uterine scar"],
  "obst138": ["cardiotocography", "late deceleration", "fetal heart rate monitoring"],
  "obst139": ["fetal ultrasound third trimester", "amniotic fluid ultrasound", "fetal breathing movements"],
  "obst140": ["cardiotocograph", "fetal monitor", "electronic fetal monitoring"],
  "obst141": ["Foley catheter balloon", "cervical ripening balloon", "balloon catheter"],
  "obst142": ["infusion pump", "intravenous infusion pump", "labor induction"],
  "obst143": ["cabergoline", "Dostinex", "dopamine agonist"],
  "obst144": ["breastfeeding latch", "breastfeeding baby", "lactation"],
  "obst145": ["Staphylococcus aureus", "toxic shock syndrome", "clindamycin"],
  "obst146": ["indometacin", "indomethacin capsules", "ductus arteriosus"],
  "obst147": ["twins ultrasound", "twin pregnancy", "twin birth"],
  "obst148": ["anti-D immunoglobulin", "Rho(D) immune globulin", "blood typing card"],
  "obst149": ["cryoprecipitate", "fresh frozen plasma", "blood components"],
  "obst150": ["placenta accreta MRI", "placenta increta", "urinary bladder"],
  "obst151": ["placenta previa", "placenta praevia", "placenta previa ultrasound"],
  "obst152": ["hydralazine", "hydralazine tablets", "sphygmomanometer"],
  "obst153": ["patellar reflex", "reflex hammer", "calcium gluconate"],
  "obst154": ["aspirin tablets", "acetylsalicylic acid tablets", "calcium carbonate tablets"],
  "obst155": ["umbilical artery Doppler", "middle cerebral artery Doppler", "fetal growth restriction"],
  "obst156": ["oral glucose tolerance test", "glucose drink", "blood glucose test"],
  "obst157": ["insulin vial", "blood glucose monitoring", "glucose meter strips"],
  "obst158": ["HIV virion", "antiretroviral drugs", "HIV-1 electron micrograph"],
  "obst159": ["secondary syphilis", "secondary syphilis palms", "Treponema pallidum"],
  "obst160": ["Toxoplasma gondii", "Toxoplasma gondii tachyzoites", "toxoplasmosis"],
  "obst161": ["RT-PCR test", "nasopharyngeal swab", "influenza virus"],
  "obst162": ["nasal cannula", "enoxaparin syringe", "oxygen therapy"],
  "obst163": ["Escherichia coli", "urine dipstick", "ampicillin"],
  "obst164": ["sickle cell anemia blood smear", "sickle cells", "hydroxyurea"],
  "obst165": ["hypochromic microcytic anemia", "iron deficiency anemia blood smear", "ferrous sulfate"],
  "obst166": ["salbutamol inhaler", "inhaler spacer", "asthma inhaler"],
  "obst167": ["pruritic urticarial papules and plaques of pregnancy", "PUPPP", "striae gravidarum"],
  "obst168": ["thyroid gland", "thyroid gland anatomy", "human chorionic gonadotropin"],
  "obst169": ["levothyroxine tablets", "levothyroxine", "thyroxine"],
  "obst170": ["ursodeoxycholic acid", "bile acid", "liver anatomy"],
  "obst171": ["double bubble sign", "duodenal atresia", "duodenal atresia radiograph"],
  "obst172": ["nuchal translucency", "chorionic villus sampling", "first trimester ultrasound"],
  "obst173": ["umbilical cord cross section", "single umbilical artery", "umbilical cord vessels"],
  "obst174": ["Cochrane logo", "Archie Cochrane", "Cochrane Collaboration"],
  "obst175": ["intensive care unit", "ICU bed", "hysterectomy specimen"],
  "gine76": ["endometrial polyp", "endometrial polyp hysteroscopy", "endometrial polyp ultrasound"],
  "gine77": ["Candida albicans", "vaginal candidiasis", "Candida albicans microscopy"],
  "gine78": ["midurethral sling", "tension-free vaginal tape", "female urethra anatomy"],
  "gine79": ["ceftriaxone", "benzathine penicillin", "azithromycin"],
  # lote 3 (sessão 8): as alternativas em imagem
  "gine80": ["endometrioma ultrasound", "ovarian endometrioma", "endometriosis ovary"],
  "gine81": ["pelvic organ prolapse", "uterine prolapse", "vaginal vault prolapse"],
  "gine82": ["incontinence pessary", "vaginal pessary", "pessary"],
  "gine83": ["subserosal fibroid", "uterine fibroids laparoscopy", "uterine leiomyoma"],
  "gine84": ["submucosal fibroid hysteroscopy", "hysteroscopy", "resectoscope"],
  "gine85": ["prolapsed fibroid", "pedunculated fibroid", "submucosal leiomyoma"],
  "gine86": ["smartphone social media", "Conselho Federal de Medicina", "physician smartphone"],
  "gine87": ["laparoscopy trocar", "laparoscopic surgery", "laparoscopic tubal ligation"],
  "repro59": ["levonorgestrel intrauterine system", "Mirena IUD", "hormonal IUD"],
}

MIN_LADO = 400


def candidatos():
    """Para cada id ainda sem candidatas, até 6 com licença aceita, JPEG/PNG, lado ≥ 400 px.
    Os ids que já estão em candidatos.json não são refeitos."""
    saida = json.load(open(CANDIDATOS, encoding="utf-8")) if os.path.exists(CANDIDATOS) else {}
    for qid, buscas in CONSULTAS.items():
        if qid in saida:
            continue
        lista = []
        for termo in buscas:
            try:
                r = commons.api({"action": "query", "generator": "search", "gsrsearch": termo, "gsrnamespace": 6,
                                 "gsrlimit": 15, "prop": "imageinfo", "iiprop": "url|extmetadata|size|mime", "iiurlwidth": 1400})
            except Exception as e:
                print(qid, termo, "ERRO", e); time.sleep(2); continue
            for p in sorted(r.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 99)):
                i = commons.info(p)
                if i["ok"] and i["mime"] in ("image/jpeg", "image/png") and (i["w"] or 0) >= MIN_LADO and (i["h"] or 0) >= MIN_LADO:
                    i["busca"] = termo
                    if all(i["titulo"] != x["titulo"] for x in lista):
                        lista.append(i)
            if len(lista) >= 4:
                break
            time.sleep(0.3)
        saida[qid] = lista[:6]
        print("%-7s %d candidatas  %s" % (qid, len(lista), (lista[0]["titulo"][:70] if lista else "— NADA —")))
    json.dump(saida, open(CANDIDATOS, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def escolher():
    c = json.load(open(CANDIDATOS, encoding="utf-8"))
    e = json.load(open(ESCOLHAS, encoding="utf-8")) if os.path.exists(ESCOLHAS) else {}
    for qid, lista in c.items():
        if qid not in e and lista:
            e[qid] = lista[0]["titulo"]
    json.dump(e, open(ESCOLHAS, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("%d escolhas; sem candidata: %s" % (len(e), [q for q in CONSULTAS if q not in e]))


def baixar(ids=None):
    e = json.load(open(ESCOLHAS, encoding="utf-8"))
    linhas = []
    for qid, titulo in e.items():
        if ids and qid not in ids:
            continue
        destino = os.path.join(PASTA, qid + ".jpg")
        if os.path.exists(destino) and not ids:
            continue
        buf = io.StringIO(); antigo = sys.stdout; sys.stdout = buf
        try:
            commons.baixar(titulo, destino)
        except (SystemExit, Exception) as ex:   # 404, rede: segue para a próxima, o gerar acusa depois
            sys.stdout = antigo; print(qid, "FALHOU:", titulo, "->", ex); continue
        finally:
            sys.stdout = antigo
        for l in buf.getvalue().splitlines():
            if l.startswith("FONTES.md: "):
                linhas.append(l[len("FONTES.md: "):].replace(destino.replace(os.sep, "/"), "figuras/" + qid + ".jpg"))
        print(qid, "ok", titulo[:60])
        time.sleep(0.4)
    fontes = os.path.join(PASTA, "FONTES.md")
    if not os.path.exists(fontes):
        open(fontes, "w", encoding="utf-8", newline="\n").write(
            "# Fontes das figuras\n\nToda imagem vem do Wikimedia Commons sob CC0, domínio público, CC BY ou CC BY-SA — nunca NC, nunca ND. "
            "A linha de `fonte:` em ferramentas/figuras.js traz autor e licença; a página de origem fica aqui. "
            "Reduzidas para no máximo 1400 px (JPEG 85) com ferramentas/commons.py, chamado por ferramentas/figuras.py.\n\n"
            "| Arquivo | Título no Commons | Autor | Licença | Página | Tamanho gravado |\n|---|---|---|---|---|---|\n")
    with open(fontes, "a", encoding="utf-8", newline="\n") as f:
        for l in linhas:
            f.write(l + "\n")


def folha(ids=None):
    """Folhas de contato: 20 miniaturas por folha, com o id em cima de cada uma."""
    from PIL import Image, ImageDraw
    ids = ids or [q for q in CONSULTAS if os.path.exists(os.path.join(PASTA, q + ".jpg"))]
    por = 20; larg, alt = 260, 220
    for n in range(0, len(ids), por):
        grupo = ids[n:n + por]
        folha_im = Image.new("RGB", (5 * larg, 4 * (alt + 22)), "white")
        d = ImageDraw.Draw(folha_im)
        for k, qid in enumerate(grupo):
            im = Image.open(os.path.join(PASTA, qid + ".jpg")).convert("RGB")
            im.thumbnail((larg - 8, alt - 8))
            x, y = (k % 5) * larg, (k // 5) * (alt + 22)
            folha_im.paste(im, (x + 4, y + 22))
            d.text((x + 6, y + 4), qid, fill="black")
        nome = os.path.join(PASTA, "_folha-%d.png" % (n // por + 1))
        folha_im.save(nome)
        print(nome, grupo)


# Segunda rodada: ids cuja primeira busca trouxe diagrama ou tema errado.
# Terceira rodada: os que ainda ficaram sem foto.



# Clínica Médica, segunda rodada: as sem candidata e as de primeira escolha ruim (2026-10-07)

# As rodadas extras são por sessão: as da Clínica Médica (cm02, cm07, cm08, cm15,
# cm17, cm23–cm25, cm27, cm30, cm39, cm40, cm42, cm46, cm48–cm50) estão no histórico
# do git (commit 1e913eb); os candidatos que elas acharam seguem em figuras/candidatos.json.
CONSULTAS2 = {
  # os que a 1ª rodada devolveu fora do tema (choque → válvula industrial; versão cefálica → "ECV" aviões e carros)
  "obst37": ["packed red blood cells transfusion bag", "blood transfusion", "massive transfusion"],
  "obst39": ["breech presentation fetus drawing", "breech baby ultrasound", "frank breech birth"],
  "gine27": ["sacrospinous ligament", "pelvis ligaments anatomy sacrotuberous", "female pelvis bones ligaments"],
}
CONSULTAS3 = {
  # 3ª rodada: a 1ª deu uma página de revista (obst05), um rabisco (obst35) e um corte sem os gêmeos (obst40)
  "obst05": ["Foley catheter balloon inflated", "urinary catheter balloon", "Foley catheter"],
  "obst35": ["sertraline tablets", "Zoloft pills", "antidepressant tablets blister"],
  "obst40": ["twin fetuses ultrasound first trimester", "dichorionic twins ultrasound lambda sign", "twins ultrasound 12 weeks"],
  "gine16": ["Gellhorn pessary", "ring pessary silicone", "pessary device prolapse"],
  "gine36": ["Treponema pallidum electron micrograph", "benzathine penicillin vial", "Treponema pallidum"],
  "gine45": ["pelvic organ prolapse illustration", "uterine prolapse diagram", "cystocele diagram"],
  "gine47": ["ureteral jet ultrasound", "rigid cystoscope instrument", "indigo carmine"],
}
CONSULTAS4 = {
  # 4ª rodada: fora do envelope (obst46 540×1110; obst50 3240×1000) e "FGR" devolveu aviões
  "obst46": ["vacuum extraction cup newborn", "ventouse obstetric cup", "obstetric vacuum delivery illustration"],
  "obst50": ["ductus venosus doppler waveform", "fetal doppler ultrasound waveform", "small for gestational age fetus ultrasound"],
}
CONSULTAS5 = {
  # 5ª rodada (Reprodução): a 1ª deu um raio X com marca d'água (repro21), gráficos e ônibus "GTT" (repro22),
  # uma cantora e moedas para "oocyte cryopreservation" (repro30) e um corredor de hospital (repro36)
  "repro22": ["fibrous dysplasia radiograph femur", "McCune-Albright syndrome", "cafe-au-lait macule neurofibromatosis"],
  "repro23": ["glucometer blood glucose test strip", "blood glucose meter finger", "glucose tolerance test drink"],
  "repro31": ["liquid nitrogen dewar cryogenic storage", "cryopreservation straws liquid nitrogen", "IVF laboratory cryostorage"],
  "repro37": ["hydrosalpinx", "fallopian tube hydrosalpinx laparoscopy", "hydrosalpinx MRI"],
}


CONSULTAS6 = {
  "onco02": ["cervical conization", "cone biopsy cervix", "cervical intraepithelial neoplasia 3 histology"],
  "onco04": ["carbon dioxide laser", "CO2 laser", "laser surgery operating room"],
  "onco05": ["squamous cell carcinoma of the cervix", "cervical cancer gross specimen", "cervix carcinoma"],
  "onco06": ["linear accelerator radiotherapy", "Varian linear accelerator", "radiation therapy machine"],
  "onco07": ["sterile gauze", "gauze bandage roll", "gauze pads"],
  "onco08": ["Tamoxifen", "tamoxifen pills", "Nolvadex"],
  "onco10": ["Gardasil", "HPV vaccine", "Gardasil 9 vial"],
  "onco12": ["high grade squamous intraepithelial lesion", "HSIL Pap smear", "cervical intraepithelial neoplasia histology"],
  "onco15": ["dysgerminoma", "ovarian dysgerminoma", "ovarian germ cell tumor"],
  # as versões "(hy)" dos diagramas do CRUK têm rótulos em armênio: procurar a original
  "onco03": ["Diagram showing stage 1B cervical cancer", "cervical cancer stage 1B diagram", "Diagram showing the size of cervical cancer"],
  "onco07": ["Diagram showing stage 3B cervical cancer", "cervical cancer stage 3B diagram", "advanced cervical cancer diagram"],
  # só há versões em armênio e árabe (a original é SVG): anatomia e peça macroscópica
  "onco03": ["uterus anatomy diagram", "cervix uteri", "female reproductive system diagram"],
  "onco07": ["cervical cancer gross pathology", "carcinoma of cervix specimen", "cervix cancer exophytic"],
}


def candidatos2(tabela=None):
    c = json.load(open(CANDIDATOS, encoding="utf-8"))
    for qid, buscas in (tabela or CONSULTAS2).items():
        novos = []
        for termo in buscas:
            try:
                r = commons.api({"action": "query", "generator": "search", "gsrsearch": termo, "gsrnamespace": 6,
                                 "gsrlimit": 15, "prop": "imageinfo", "iiprop": "url|extmetadata|size|mime", "iiurlwidth": 1400})
            except Exception as e:
                print(qid, termo, "ERRO", e); time.sleep(2); continue
            for p in sorted(r.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 99)):
                i = commons.info(p)
                if i["ok"] and i["mime"] in ("image/jpeg", "image/png") and (i["w"] or 0) >= MIN_LADO and (i["h"] or 0) >= MIN_LADO:
                    i["busca"] = termo
                    if all(i["titulo"] != x["titulo"] for x in novos + c.get(qid, [])):
                        novos.append(i)
            time.sleep(0.3)
        c[qid] = novos[:10] + c.get(qid, [])
        print(qid)
        for i in novos[:10]:
            print("    ", i["titulo"][5:95], "|", i["w"], "x", i["h"], "|", i["lic"][:14], "|", i["busca"])
    json.dump(c, open(CANDIDATOS, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


# Autores que o Commons devolve sujos (HTML, aviso, "?") — o nome que entra na fonte.
AUTORES = {
}


def gerar():
    """figuras/figuras.json (fatos da máquina: arquivo, tamanho, autor, licença,
    página) e figuras/FONTES.md, os dois a partir de escolhas.json + candidatos.json
    + os arquivos gravados. A legenda fica à parte, em ferramentas/legendas.js."""
    import re
    from PIL import Image
    c = json.load(open(CANDIDATOS, encoding="utf-8"))
    e = json.load(open(ESCOLHAS, encoding="utf-8"))
    saida = {}
    linhas = ["# Fontes das figuras", "",
              "Toda imagem vem do Wikimedia Commons sob CC0, domínio público, CC BY ou CC BY-SA — nunca NC, nunca ND. "
              "Cada uma foi reduzida para no máximo 1400 px (JPEG 85) por ferramentas/commons.py, chamado por ferramentas/figuras.py; "
              "a escolha está em figuras/escolhas.json e a legenda em ferramentas/legendas.js. "
              "GERADO por `python ferramentas/figuras.py gerar` — não edite à mão.", "",
              "| Questão | Arquivo | Título no Commons | Autor | Licença | Tamanho gravado |", "|---|---|---|---|---|---|"]
    for qid in CONSULTAS:
        titulo = e.get(qid)
        if not titulo:
            print(qid, "SEM ESCOLHA"); continue
        # a escolha pode ter vindo da lista de outra questão (a busca de cir02 achou a foto de cir03)
        info = next((i for i in c.get(qid, []) if i["titulo"] == titulo), None) or next((i for l in c.values() for i in l if i["titulo"] == titulo), None)
        if not info:
            print(qid, "escolha fora de candidatos.json:", titulo); continue
        arq = os.path.join(PASTA, qid + ".jpg")
        if not os.path.exists(arq):
            print(qid, "arquivo não baixado"); continue
        im = Image.open(arq); w, h = im.size
        autor = AUTORES.get(qid) or re.sub(r"<[^>]+>", "", info.get("autor") or "").strip() or "autor não informado"
        autor = re.sub(r"\s+", " ", autor)
        autor = re.sub(r"\s*\(talk\)", "", autor)
        autor = re.sub(r"\s+from\s+[A-Z].*$", "", autor)
        fonte = "%s · %s · Wikimedia Commons" % (autor, info["lic"])
        saida[qid] = {"src": "figuras/%s.jpg" % qid, "w": w, "h": h, "fonte": fonte, "titulo": titulo, "pagina": info["pagina"], "bytes": os.path.getsize(arq)}
        linhas.append("| %s | %s | [%s](%s) | %s | %s | %d×%d, %d KB |" % (qid, saida[qid]["src"], titulo.replace("|", "\\|"), info["pagina"], autor.replace("|", "\\|"), info["lic"], w, h, saida[qid]["bytes"] // 1024))
    json.dump(saida, open(os.path.join(PASTA, "figuras.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(os.path.join(PASTA, "FONTES.md"), "w", encoding="utf-8", newline="\n").write("\n".join(linhas) + "\n")
    print("%d figuras em figuras/figuras.json e figuras/FONTES.md" % len(saida))
    for qid, f in saida.items():
        print("%-7s %4dx%-4d %4d KB  %s" % (qid, f["w"], f["h"], f["bytes"] // 1024, f["fonte"][:70]))


if __name__ == "__main__":
    modo = sys.argv[1] if len(sys.argv) > 1 else ""
    if modo == "candidatos":
        candidatos()
    elif modo == "candidatos2":
        candidatos2()
    elif modo == "candidatos3":
        candidatos2(CONSULTAS3)
    elif modo == "candidatos4":
        candidatos2(CONSULTAS4)
    elif modo == "candidatos5":
        candidatos2(CONSULTAS5)
    elif modo == "candidatos6":
        candidatos2(CONSULTAS6)
    elif modo == "escolher":
        escolher()
    elif modo == "baixar":
        baixar(sys.argv[2:] or None)
    elif modo == "gerar":
        gerar()
    elif modo == "folha":
        folha(sys.argv[2:] or None)
    elif modo == "trocar" and len(sys.argv) == 4:
        e = json.load(open(ESCOLHAS, encoding="utf-8")); e[sys.argv[2]] = sys.argv[3]
        json.dump(e, open(ESCOLHAS, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        p = os.path.join(PASTA, sys.argv[2] + ".jpg")
        if os.path.exists(p): os.remove(p)
        baixar([sys.argv[2]])
    else:
        print(__doc__)
