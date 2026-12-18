from pathlib import Path
import html
import json

root = Path(__file__).resolve().parent.parent
words = {}
def w(key, en, zh, fa):
    words[key] = dict(en=en, zh=zh, fa=fa)

w('home','Home','首页','خانه')
w('projects','Projects','项目','پروژه‌ها')
w('profile','Profile','个人简介','نمایه حرفه‌ای')
w('contact','Contact','联系','تماس')
w('email','Email','电子邮件','ایمیل')
w('nav','Main navigation','主导航','پیمایش اصلی')
w('language','Language','语言','زبان')
w('skip','Skip to content','跳至正文','رفتن به محتوای اصلی')
w('brand','Moses Liu','Moses Liu（刘铜）','موسس لیو')
w('discipline','Engineering × Renewable Energy × AI','工程 × 可再生能源 × AI','مهندسی × انرژی تجدیدپذیر × AI')
w('independent','Independent Engineering & AI Professional','独立工程与人工智能专业人士','متخصص مستقل مهندسی و هوش مصنوعی')
w('hero','Engineering the Future of Intelligent Systems','面向未来的智能系统工程','مهندسی آینده سامانه‌های هوشمند')
w('intro','Connecting renewable energy engineering, field data and applied AI, from practical workflows to project decisions.','连接可再生能源工程、现场数据与应用人工智能，贯穿实际工作流与项目决策。','پیوند مهندسی انرژی تجدیدپذیر، داده‌های میدانی و هوش مصنوعی کاربردی، از فرایندهای عملی تا تصمیم‌های پروژه.')
w('explore','Explore selected work','查看精选工作','مشاهده کارهای منتخب')
w('professional','Professional profile','专业简介','نمایه حرفه‌ای')
w('practice','Independent practice','独立实践','فعالیت مستقل')
w('perspective','01 / Perspective','01 / 工作视角','01 / دیدگاه')
w('perspectiveText','My work connects renewable energy project engineering, field surveying and cost analysis through clear, usable workflows.','我的工作通过清晰实用的工作流，将可再生能源项目工程、现场测量与成本分析联系起来。','کار من مهندسی پروژه‌های انرژی تجدیدپذیر، نقشه‌برداری میدانی و تحلیل هزینه را با فرایندهای روشن و کاربردی پیوند می‌دهد.')
w('statement','Engineering connects physical systems with informed decisions.','工程将物理系统与有依据的决策连接起来。','مهندسی سامانه‌های فیزیکی را به تصمیم‌های آگاهانه پیوند می‌دهد.')
w('quote','Good engineering makes complexity understandable and decisions more reliable.','良好的工程实践让复杂问题易于理解，让决策更加可靠。','مهندسی خوب پیچیدگی را قابل فهم و تصمیم‌ها را قابل اتکاتر می‌کند.')
w('renewable','Renewable energy engineering','可再生能源工程','مهندسی انرژی تجدیدپذیر')
w('field','Field data & spatial workflows','现场数据与空间工作流','داده‌های میدانی و فرایندهای مکانی')
w('costAI','Cost analysis & applied AI','成本分析与应用 AI','تحلیل هزینه و هوش مصنوعی کاربردی')
w('capLabel','02 / Capabilities','02 / 能力领域','02 / حوزه‌های توانمندی')
w('capTitle','Engineering capabilities','工程能力领域','توانمندی‌های مهندسی')
w('capIntro','Engineering coordination, field workflows and structured digital analysis.','工程协调、现场工作流与结构化数字分析。','هماهنگی مهندسی، فرایندهای میدانی و تحلیل دیجیتال ساختاریافته.')
w('epcTitle','Solar EPC Engineering','光伏 EPC 工程','مهندسی EPC خورشیدی')
w('epcCap','Project coordination, technical interfaces, field execution considerations and documentation for utility-scale solar PV.','面向大型光伏项目的工程协调、技术接口、现场实施考量与文件管理。','هماهنگی پروژه، رابط‌های فنی، ملاحظات اجرای میدانی و مستندسازی برای نیروگاه‌های خورشیدی بزرگ.')
w('rtkTitle','RTK Surveying & GIS','RTK 测量与 GIS','نقشه‌برداری RTK و GIS')
w('rtkCap','Survey-to-layout workflows, coordinate validation, pile setting-out and spatial data quality checks.','从测量到布置的工作流、坐标验证、桩位放样与空间数据质量检查。','فرایندهای برداشت تا جانمایی، اعتبارسنجی مختصات، پیاده‌سازی شمع و کنترل کیفیت داده‌های مکانی.')
w('costTitle','EPC Cost Analysis','EPC 成本分析','تحلیل هزینه EPC')
w('costCap','Structured BOMs, equipment weights, procurement comparisons, logistics assumptions and transparent cost models.','结构化 BOM、设备重量、采购比较、物流假设与透明的成本模型。','فهرست ساختاریافته مواد، وزن تجهیزات، مقایسه خرید، فرض‌های لجستیکی و مدل‌های شفاف هزینه.')
w('aiTitle','AI for Engineering Workflows','AI 辅助工程工作流','هوش مصنوعی در فرایندهای مهندسی')
w('aiCap','Use AI to organize project information, support analysis and assist repeatable engineering tasks.','利用 AI 整理项目资料、辅助分析并支持可重复的工程任务。','استفاده از هوش مصنوعی برای سامان‌دهی اطلاعات پروژه، کمک به تحلیل و کارهای تکرارپذیر مهندسی.')
w('visual1','Field data / Survey & layout','现场数据 / 测量与布置','داده میدانی / برداشت و جانمایی')
w('visual2','Solar engineering / EPC','光伏工程 / EPC','مهندسی خورشیدی / EPC')
w('visual3','Digital workflows / Applied AI','数字工作流 / 应用 AI','فرایندهای دیجیتال / هوش مصنوعی کاربردی')
w('workLabel','03 / Selected work','03 / 精选工作','03 / کارهای منتخب')
w('workTitle','Selected engineering work','精选工程实践','کارهای مهندسی منتخب')
w('workIntro','Field workflows and project studies, with scope and status stated for each case.','现场工作流与项目研究，各案例均说明范围和状态。','فرایندهای میدانی و مطالعات پروژه با شرح دامنه و وضعیت هر مورد.')
w('rtkCase','PV RTK Surveying & Layout Workflow','光伏 RTK 测量与布置工作流','فرایند نقشه‌برداری و جانمایی RTK فتوولتائیک')
w('rtkSummary','From site coordinates to structured pile setting-out workflows.','从场址坐标到结构化桩位放样工作流。','از مختصات سایت تا فرایند ساختاریافته پیاده‌سازی شمع.')
w('rtkTag','Field workflow / Practice','现场工作流 / 实践','فرایند میدانی / تجربه عملی')
w('epcSummary','Engineering coordination across design interfaces and site execution.','设计接口与现场实施中的工程协调。','هماهنگی مهندسی میان رابط‌های طراحی و اجرای میدانی.')
w('epcTag','Project engineering / Practice','项目工程 / 实践','مهندسی پروژه / تجربه عملی')
w('costSummary','Cost and logistics models built on documented project assumptions.','基于已记录项目假设的成本与物流模型。','مدل‌های هزینه و لجستیک بر پایه فرض‌های مستند پروژه.')
w('costTag','Cost model / Study','成本模型 / 研究','مدل هزینه / مطالعه')
w('principles','04 / Working principles','04 / 工作原则','04 / اصول کاری')
w('principleTitle','Engineering discipline','工程工作规范','انضباط مهندسی')
w('p1','Evidence first','证据优先','اولویت شواهد')
w('p1Title','Verify inputs','核实输入','بررسی ورودی‌ها')
w('p1Text','Separate verified inputs, field observations and preliminary assumptions. Make uncertainty visible.','区分已核实输入、现场观察与初步假设，明确呈现不确定性。','ورودی‌های تأییدشده، مشاهدات میدانی و فرض‌های اولیه را جدا کنید و ابهام را آشکار سازید.')
w('p2','Built for the field','面向现场','متناسب با میدان')
w('p2Title','Practical workflows','实用工作流','فرایندهای عملی')
w('p2Text','Prefer clear workflows and usable documentation for real project conditions.','采用适合实际项目条件的清晰工作流和实用文件。','فرایندهای روشن و مستندات قابل استفاده در شرایط واقعی پروژه را در اولویت قرار دهید.')
w('p3','Transparent models','透明模型','مدل‌های شفاف')
w('p3Title','Traceable decisions','可追溯决策','تصمیم‌های قابل پیگیری')
w('p3Text','Keep quantities, sources, dates and calculation logic reviewable.','确保工程量、来源、日期和计算逻辑可供复核。','مقادیر، منابع، تاریخ‌ها و منطق محاسبات را قابل بازبینی نگه دارید.')
w('p4','Responsible AI','负责任地使用 AI','هوش مصنوعی مسئولانه')
w('p4Title','Human judgement','人工判断','قضاوت انسانی')
w('p4Text','Use AI to support analysis while keeping engineering verification explicit.','使用 AI 辅助分析，并明确保留工程验证环节。','از هوش مصنوعی برای کمک به تحلیل استفاده کنید و بررسی مهندسی را به‌روشنی حفظ کنید.')
w('contactLabel','05 / Contact','05 / 联系','05 / تماس')
w('cta','Discuss engineering collaboration','探讨工程合作','گفت‌وگو درباره همکاری مهندسی')
w('ctaText','For engineering collaboration, project discussions or professional opportunities.','欢迎交流工程合作、项目讨论或专业工作机会。','برای همکاری مهندسی، گفت‌وگو درباره پروژه‌ها یا فرصت‌های حرفه‌ای.')
w('start','Start a conversation','开始交流','شروع گفت‌وگو')
w('projectLabel','Portfolio / Selected work','作品集 / 精选工作','نمونه‌کار / کارهای منتخب')
w('projectTitle','Engineering projects and studies','工程项目与研究','پروژه‌ها و مطالعات مهندسی')
w('projectIntro','Selected field workflows, project engineering and analytical studies. Each case distinguishes practical involvement from study assumptions.','精选现场工作流、项目工程与分析研究。各案例区分实践参与和研究假设。','گزیده‌ای از فرایندهای میدانی، مهندسی پروژه و مطالعات تحلیلی. هر مورد مشارکت عملی را از فرض‌های مطالعه جدا می‌کند.')
w('practiceTag','Practice / Workflow','实践 / 工作流','تجربه عملی / فرایند')
w('projectRtk','Coordinate checks, survey data preparation, row logic and pile setting-out support.','坐标检查、测量数据准备、行列逻辑与桩位放样支持。','بررسی مختصات، آماده‌سازی داده‌های برداشت، منطق ردیف‌ها و پشتیبانی پیاده‌سازی شمع.')
w('epcProject','Technical coordination and field execution interfaces for ground-mounted PV.','地面光伏项目的技术协调与现场实施接口。','هماهنگی فنی و رابط‌های اجرای میدانی برای سامانه‌های خورشیدی زمینی.')
w('costProject','Procurement BOM, weight and logistics assumptions, and scenario-based cost analysis.','采购 BOM、重量与物流假设及情景成本分析。','فهرست مواد خرید، فرض‌های وزن و لجستیک و تحلیل هزینه بر اساس سناریو.')
w('epcProjectTag','Practice / Project experience','实践 / 项目经验','تجربه عملی / تجربه پروژه')
w('costProjectTag','Study / Model development','研究 / 模型开发','مطالعه / توسعه مدل')
w('profileLabel','Profile / Moses Liu','简介 / Moses Liu（刘铜）','نمایه / موسس لیو')
w('profileTitle','Bridging projects and intelligent workflows','连接工程项目与智能工作流','پیوند پروژه‌ها و فرایندهای هوشمند')
w('profileText','My professional focus spans renewable energy engineering, field surveying, EPC cost analysis and applied AI. I value practical execution, transparent assumptions and structured information for decisions.','我的专业关注领域包括可再生能源工程、现场测量、EPC 成本分析与应用 AI。我重视实际执行、透明假设及支持决策的结构化信息。','تمرکز حرفه‌ای من مهندسی انرژی تجدیدپذیر، نقشه‌برداری میدانی، تحلیل هزینه EPC و هوش مصنوعی کاربردی است. اجرای عملی، فرض‌های شفاف و اطلاعات ساختاریافته برای تصمیم‌گیری را ارزشمند می‌دانم.')
w('profileLimit','This profile describes work domains. Employment dates, qualifications and delivery metrics are omitted unless verified and approved for publication.','本简介介绍工作领域。未经核实并获准公开的任职日期、资质和交付指标均不列出。','این نمایه حوزه‌های کاری را شرح می‌دهد. تاریخ‌های اشتغال، مدارک و شاخص‌های تحویل بدون تأیید و مجوز انتشار درج نمی‌شوند.')
w('domains','Core domains','核心领域','حوزه‌های اصلی')
w('d1','Utility-scale solar PV EPC engineering and coordination','大型光伏 EPC 工程与协调','مهندسی و هماهنگی EPC نیروگاه‌های خورشیدی بزرگ')
w('d2','RTK surveying, coordinate systems, GIS and layout workflows','RTK 测量、坐标系统、GIS 与布置工作流','نقشه‌برداری RTK، سامانه‌های مختصات، GIS و فرایندهای جانمایی')
w('d3','Engineering quantities, procurement BOM and logistics modelling','工程量、采购 BOM 与物流建模','مقادیر مهندسی، فهرست مواد خرید و مدل‌سازی لجستیک')
w('d4','Applied AI for technical documentation and repeatable workflows','应用 AI 支持技术文件与可重复工作流','هوش مصنوعی کاربردی برای مستندات فنی و فرایندهای تکرارپذیر')
w('d5','Cross-functional communication in international project environments','国际项目环境中的跨职能沟通','ارتباط میان‌تیمی در محیط پروژه‌های بین‌المللی')
w('privacy','Project details are anonymized. Client names, site coordinates, commercial quotations and confidential documents are excluded.','项目细节已匿名处理，不公开客户名称、场址坐标、商业报价及保密文件。','جزئیات پروژه بی‌نام شده‌اند. نام مشتریان، مختصات سایت، پیشنهادهای تجاری و اسناد محرمانه درج نمی‌شوند.')
w('caseLabel','Case study / Moses Liu','案例研究 / Moses Liu（刘铜）','مطالعه موردی / موسس لیو')
w('scope','Scope & status','范围与状态','دامنه و وضعیت')
w('back','Back to projects','返回项目列表','بازگشت به پروژه‌ها')
w('rtkDesc','A structured workflow connecting site survey data, coordinate validation and PV pile-setting-out preparation.','将场址测量数据、坐标验证与光伏桩位放样准备连接起来的结构化工作流。','فرایندی ساختاریافته برای پیوند داده‌های برداشت سایت، اعتبارسنجی مختصات و آماده‌سازی پیاده‌سازی شمع‌های خورشیدی.')
w('rtkFocus','Workflow focus','工作流重点','تمرکز فرایند')
w('r1','Review the coordinate reference system, projection zone, units and control-point consistency.','检查坐标参考系统、投影带、单位及控制点一致性。','سامانه مرجع مختصات، زون تصویر، واحدها و سازگاری نقاط کنترل را بررسی کنید.')
w('r2','Prepare and validate survey point datasets before field use.','外业使用前准备并验证测量点数据集。','داده‌های نقاط برداشت را پیش از استفاده میدانی آماده و اعتبارسنجی کنید.')
w('r3','Organize row and pile sequence logic for repeatable RTK setting-out.','整理行与桩位排序逻辑，支持可重复的 RTK 放样。','منطق ترتیب ردیف‌ها و شمع‌ها را برای پیاده‌سازی تکرارپذیر RTK تنظیم کنید.')
w('r4','Compare field observations with the latest approved layout and record deviations.','将现场观察与最新批准的布置图比较并记录偏差。','مشاهدات میدانی را با آخرین جانمایی تأییدشده مقایسه و انحراف‌ها را ثبت کنید.')
w('controls','Engineering controls','工程控制','کنترل‌های مهندسی')
w('rtkControl','Confirm coordinate systems, zones, local transformations and approved design revisions for each site. Survey outputs alone do not authorize construction.','每个场址均需确认坐标系统、分带、局部转换及已批准的设计版本。测量成果本身不能作为施工授权。','برای هر سایت، سامانه مختصات، زون‌ها، تبدیل‌های محلی و بازنگری‌های تأییدشده طراحی را بررسی کنید. خروجی برداشت به‌تنهایی مجوز ساخت نیست.')
w('rtkScope','Based on practical participation in PV site surveying and workflow development using RTK equipment. This case describes the process and engineering considerations.','基于使用 RTK 设备参与光伏场址测量及工作流开发的实践。本案例描述流程与工程考量。','بر پایه مشارکت عملی در نقشه‌برداری سایت خورشیدی و توسعه فرایند با تجهیزات RTK. این مورد فرایند و ملاحظات مهندسی را شرح می‌دهد.')
w('rtkNote','Site coordinates, control points and client-specific drawings are omitted.','场址坐标、控制点及客户专用图纸均未公开。','مختصات سایت، نقاط کنترل و نقشه‌های اختصاصی مشتری درج نشده‌اند.')
w('epcDesc','Engineering coordination across technical interfaces for ground-mounted solar PV delivery.','地面光伏项目实施中各技术接口的工程协调。','هماهنگی مهندسی میان رابط‌های فنی برای اجرای پروژه خورشیدی زمینی.')
w('epcFocus','Engineering focus','工程重点','تمرکز مهندسی')
w('e1','Translate project requirements into coordinated technical work packages.','将项目需求转化为相互协调的技术工作包。','نیازهای پروژه را به بسته‌های کاری فنی هماهنگ تبدیل کنید.')
w('e2','Connect civil, structural, electrical and site execution interfaces.','协调土建、结构、电气与现场实施接口。','رابط‌های عمران، سازه، برق و اجرای میدانی را هماهنگ کنید.')
w('e3','Review layout assumptions, equipment interfaces and constructability questions.','审查布置假设、设备接口及可施工性问题。','فرض‌های جانمایی، رابط‌های تجهیزات و مسائل قابلیت اجرا را بررسی کنید.')
w('e4','Track open technical items and distinguish confirmed inputs from field-verification items.','跟踪未解决的技术事项，区分已确认输入与待现场复核事项。','موارد فنی باز را پیگیری و ورودی‌های تأییدشده را از موارد نیازمند بررسی میدانی جدا کنید.')
w('delivery','Delivery discipline','交付管理','اصول تحویل')
w('epcControl','Keep preliminary studies and concepts separate from approved-for-construction documents. Verify site geotechnical, topographic and utility requirements formally.','将初步研究和概念与批准施工的文件区分。场址岩土、地形及公用设施要求须经正式核实。','مطالعات و مفاهیم اولیه را از اسناد تأییدشده برای اجرا جدا نگه دارید. الزامات ژئوتکنیک، توپوگرافی و تأسیسات سایت را به‌طور رسمی بررسی کنید.')
w('epcScope','Reflects practical project involvement and engineering coordination in solar PV work. Client identities, confidential drawings and unverified delivery metrics are excluded.','体现光伏项目实践参与和工程协调工作。不公开客户身份、保密图纸及未经核实的交付指标。','بازتاب مشارکت عملی و هماهنگی مهندسی در پروژه‌های خورشیدی است. هویت مشتریان، نقشه‌های محرمانه و شاخص‌های تأییدنشده درج نمی‌شوند.')
w('epcNote','Project capacities and specifications require confirmation and publication approval before being presented as verified outcomes.','项目容量与技术规格须经确认并获准公开后，方可作为已核实成果展示。','ظرفیت‌ها و مشخصات پروژه پیش از ارائه به‌عنوان نتایج تأییدشده نیازمند بررسی و مجوز انتشار هستند.')
w('costDesc','A transparent approach to EPC cost estimation through structured quantities, equipment weights and logistics scenarios.','通过结构化工程量、设备重量及物流情景透明地估算 EPC 成本。','رویکردی شفاف برای برآورد هزینه EPC با مقادیر ساختاریافته، وزن تجهیزات و سناریوهای لجستیکی.')
w('model','Model structure','模型结构','ساختار مدل')
w('c1','Organize equipment and material BOMs with traceable technical descriptions.','整理设备与材料 BOM，附上可追溯的技术描述。','فهرست مواد و تجهیزات را با شرح فنی قابل پیگیری تنظیم کنید.')
w('c2','Estimate weights and packaging and logistics requirements by equipment category.','按设备类别估算重量、包装及物流要求。','وزن و نیازهای بسته‌بندی و لجستیک را بر اساس دسته تجهیزات برآورد کنید.')
w('c3','Compare procurement and transport scenarios using dated source inputs.','使用标明日期的来源数据比较采购与运输情景。','سناریوهای خرید و حمل را با ورودی‌های دارای تاریخ مقایسه کنید.')
w('c4','Separate known quantities, provisional allowances and unpriced scope.','区分已知工程量、暂定预留量与未计价范围。','مقادیر معلوم، برآوردهای موقت و دامنه بدون قیمت را جدا کنید.')
w('c5','Express unit costs consistently and show sensitivity to key assumptions.','统一表达单位成本，并展示其对关键假设的敏感性。','هزینه‌های واحد را یکسان بیان کنید و حساسیت به فرض‌های کلیدی را نشان دهید.')
w('governance','Model governance','模型管理','مدیریت مدل')
w('costControl','Freight, customs, taxes, insurance, exchange rates and supplier quotations are time-sensitive. Record a source and reference date for every input.','运费、关税、税费、保险、汇率及供应商报价均随时间变化。每项输入均应记录来源和参考日期。','کرایه حمل، گمرک، مالیات، بیمه، نرخ ارز و پیشنهادهای تأمین‌کنندگان وابسته به زمان هستند. برای هر ورودی منبع و تاریخ مرجع ثبت کنید.')
w('costScope','This is analytical model development and project-planning study. It does not represent a final tender price or certified project budget.','本案例为分析模型开发与项目规划研究，不代表最终投标价或认证项目预算。','این مورد توسعه مدل تحلیلی و مطالعه برنامه‌ریزی پروژه است. قیمت نهایی مناقصه یا بودجه تأییدشده پروژه محسوب نمی‌شود.')
w('costNote','Capacity, storage configuration, voltage and logistics scenarios remain study assumptions unless formally verified. Supplier prices and confidential commercial information are excluded.','容量、储能配置、电压与物流情景均为研究假设，除非经过正式核实。不公开供应商价格及保密商业信息。','ظرفیت، پیکربندی ذخیره‌سازی، ولتاژ و سناریوهای لجستیکی تا زمان تأیید رسمی فرض‌های مطالعه هستند. قیمت تأمین‌کنندگان و اطلاعات تجاری محرمانه درج نمی‌شوند.')
w('description','Moses Liu’s engineering portfolio covers renewable energy, field surveying, EPC cost analysis and applied AI.','Moses Liu 的工程作品集涵盖可再生能源、现场测量、EPC 成本分析与应用 AI。','نمونه‌کار مهندسی موسس لیو شامل انرژی تجدیدپذیر، نقشه‌برداری میدانی، تحلیل هزینه EPC و هوش مصنوعی کاربردی است.')
w('scroll','Scroll to explore','向下浏览','برای مشاهده بیشتر پیمایش کنید')

import re
technical = re.compile(r'(?<![A-Za-z0-9])(?:RTK|GIS|EPC|BOMs?|PV|AI|KML|GitHub|[0-9]+)(?![A-Za-z0-9])')
def formatted(s):
    out, pos = '', 0
    for m in technical.finditer(s):
        out += html.escape(s[pos:m.start()]) + '<bdi dir="ltr">' + html.escape(m.group()) + '</bdi>'
        pos = m.end()
    return out + html.escape(s[pos:])
def t(key, tag='span', cls=''):
    attr = f' class="{cls}"' if cls else ''
    return f'<{tag}{attr} data-i18n="{key}">{formatted(words[key]["en"])}</{tag}>'
def link(path, key, cls=''):
    return f'<a href="{path}"' + (f' class="{cls}"' if cls else '') + f' data-i18n="{key}">{formatted(words[key]["en"])}</a>'
def items(keys):
    return '<ul>' + ''.join(t(k,'li') for k in keys.split()) + '</ul>'
def hero(label, title, desc, tag=None):
    art = {'rtkCase':'survey', 'epcTitle':'epc', 'costTitle':'cost'}.get(title, 'architecture')
    return '<section class="pagehero"><div class="wrap">' + t(label,'div','eyebrow') + (t(tag,'span','tag') if tag else '') + t(title,'h1') + t(desc,'p') + f'</div><div class="page-art" aria-hidden="true"><img src="assets/reference-{art}.webp" alt=""></div></section>'
def casecard(key, title, desc, tag, n):
    art = {'rtk':'survey', 'epc':'epc', 'cost':'cost'}[key]
    return f'<a class="case" href="case-{key}.html"><div class="case-copy"><bdi class="case-no" dir="ltr">0{n}</bdi>' + t(title,'h3') + t(desc,'p') + t(tag,'span','tag') + f'</div><div class="case-art" aria-hidden="true"><img src="assets/reference-{art}.webp" alt=""></div></a>'
cards_home = ''.join(casecard(*row) for row in [
    ('rtk','rtkCase','rtkSummary','rtkTag',1),('epc','epcTitle','epcSummary','epcTag',2),('cost','costTitle','costSummary','costTag',3)])
cards_project = ''.join(casecard(*row) for row in [
    ('rtk','rtkCase','projectRtk','practiceTag',1),('epc','epcTitle','epcProject','epcProjectTag',2),('cost','costTitle','costProject','costProjectTag',3)])
home = '<section class="hero"><div class="wrap hero-heading">' + t('independent','div','eyebrow') + t('hero','h1') + '</div><div class="hero-art" aria-hidden="true"><img src="assets/reference-architecture.webp" alt="" width="752" height="277"></div><div class="wrap hero-bottom"><div>' + t('intro','p') + '<div class="actions">' + link('projects.html','explore','btn') + link('profile.html','professional','btn ghost') + '</div></div>' + link('#perspective','scroll','scroll-link') + '</div></section>'
home += '<section id="perspective" class="section statement"><div class="wrap statement-grid"><div>' + t('perspective','div','eyebrow') + t('perspectiveText','p') + '</div><div>' + t('statement','h2') + t('quote','div','quote') + '</div></div><div class="wrap stats">' + ''.join(f'<div class="stat"><strong><bdi dir="ltr">0{i}</bdi></strong>{t(k)}</div>' for i,k in enumerate(['renewable','field','costAI'],1)) + '</div></section>'
home += '<section class="section capabilities"><div class="wrap">' + t('capLabel','div','eyebrow') + t('capTitle','h2') + t('capIntro','p','intro') + '<div class="cap-grid">' + ''.join('<div class="cap-item">' + t(a,'h3') + t(b,'p') + '</div>' for a,b in [('epcTitle','epcCap'),('rtkTitle','rtkCap'),('costTitle','costCap'),('aiTitle','aiCap')]) + '</div></div></section>'
home += '<section class="section featured"><div class="wrap"><div class="section-head"><div>' + t('workLabel','div','eyebrow') + t('workTitle','h2') + '</div>' + t('workIntro','p','intro') + '</div><div class="cases">' + cards_home + '</div></div></section>'
home += '<section class="section principles"><div class="wrap">' + t('principles','div','eyebrow') + t('principleTitle','h2') + '<div class="principle-grid">' + ''.join('<div class="principle">' + t(f'p{i}','span','eyebrow') + t(f'p{i}Title','h3') + t(f'p{i}Text','p') + '</div>' for i in range(1,5)) + '</div></div></section>'
home += '<section class="cta"><div class="wrap">' + t('contactLabel','div','eyebrow') + t('cta','h2') + t('ctaText','p') + link('mailto:webberoo@gmail.com','start','btn') + '</div></section>'
projects = hero('projectLabel','projectTitle','projectIntro') + '<section class="section"><div class="wrap cases">' + cards_project + '</div></section>'
profile = hero('profileLabel','profileTitle','discipline') + '<section class="section"><div class="wrap detail"><div>' + t('brand','h2') + t('profileText','p') + t('profileLimit','p') + '</div><aside>' + t('domains','h2') + items('d1 d2 d3 d4 d5') + t('privacy','div','note') + '</aside></div></section>'
def casepage(title, desc, tag, focus, bullets, control, controltext, scope, note):
    return hero('caseLabel',title,desc,tag) + '<section class="section"><div class="wrap detail"><div>' + t(focus,'h2') + items(bullets) + t(control,'h2') + t(controltext,'p') + '</div><aside>' + t('scope','h2') + t(scope,'p') + t(note,'div','note') + '<p>' + link('projects.html','back','btn ghost') + '</p></aside></div></section>'
pages = {
    'index.html': ('independent', home, 'intro'),
    'projects.html': ('projectTitle', projects, 'projectIntro'),
    'profile.html': ('profile', profile, 'profileText'),
    'case-rtk.html': ('rtkCase',casepage('rtkCase','rtkDesc','rtkTag','rtkFocus','r1 r2 r3 r4','controls','rtkControl','rtkScope','rtkNote'),'rtkDesc'),
    'case-epc.html': ('epcTitle',casepage('epcTitle','epcDesc','epcTag','epcFocus','e1 e2 e3 e4','delivery','epcControl','epcScope','epcNote'),'epcDesc'),
    'case-cost.html': ('costTitle',casepage('costTitle','costDesc','costTag','model','c1 c2 c3 c4 c5','governance','costControl','costScope','costNote'),'costDesc'),
}
base = 'https://webberoo-prog.github.io/moses-ai-engineering-lab/'
for filename, (title, body, desc) in pages.items():
    url = base + ('' if filename == 'index.html' else filename)
    titletext = words[title]['en'] + ' | Moses Liu' if title != 'independent' else 'Independent Engineering & AI Professional | Moses Liu'
    head = f'''<!doctype html>
<html lang="en" dir="ltr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#03070d">
  <title data-i18n-title="{title}">{html.escape(titletext)}</title>
  <meta name="description" data-i18n-content="{desc}" content="{html.escape(words[desc]['en'],quote=True)}">
  <meta property="og:title" data-i18n-title="{title}" content="{html.escape(titletext,quote=True)}">
  <meta property="og:description" data-i18n-content="{desc}" content="{html.escape(words[desc]['en'],quote=True)}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{url}">
  <link rel="canonical" href="{url}">
  <link rel="icon" href="assets/favicon.svg">
  <link rel="stylesheet" href="assets/site.css?v=3.2">
  <script defer src="assets/i18n.js?v=3.2"></script>
  <script defer src="assets/site.js?v=3.2"></script>
</head>'''
    header = '<body>' + link('#main','skip','skip') + '<header class="topbar"><div class="wrap nav"><a class="brand" href="index.html">' + t('brand') + '</a><nav class="navlinks" data-i18n-label="nav" aria-label="Main navigation">' + link('index.html','home') + link('projects.html','projects') + link('profile.html','profile') + link('mailto:webberoo@gmail.com','contact','contact') + '</nav><label class="language">' + t('language','span','sr-only') + '''<select id="language"><option value="en" lang="en">English</option><option value="zh" lang="zh-Hans">简体中文</option><option value="fa" lang="fa">فارسی</option></select></label></div></header>'''
    footer = '<footer class="footer"><div class="wrap foot"><div>' + t('brand','b') + t('discipline','div') + '</div><div class="footlinks">' + link('projects.html','projects') + link('profile.html','profile') + '<a href="mailto:webberoo@gmail.com"><bdi dir="ltr">webberoo@gmail.com</bdi></a><a href="https://github.com/webberoo-prog/moses-ai-engineering-lab"><bdi dir="ltr">GitHub</bdi></a></div><div>© <bdi dir="ltr">2026</bdi> ' + t('brand') + '</div></div></footer></body></html>'
    output = head + '\n' + header + '\n<main id="main">' + body + '</main>\n' + footer + '\n'
    output = re.sub(r'(?=<(?:section|header|footer|nav|main|aside|h[123]|p|ul|li|div)\b)', '\n', output)
    (root / filename).write_text(output, encoding='utf-8')
(root / 'assets/i18n.js').write_text('/* Complete portfolio translations. */\nconst portfolioWords = ' + json.dumps(words, ensure_ascii=False, indent=2) + ';\n', encoding='utf-8')
