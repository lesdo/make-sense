# F07 检索类案例：工具调用与原始返回（逐字转写）

> 来源：执行会话轨迹 `system/trajectory.jsonl` 第 52、53、145 行；原始 JSON 行见同目录 `R13-R14-tool-calls.jsonl`。

> 说明：以下两次调用由 **R14（with_skill 条件）** 发起；R13 为无技能基线，未调用任何工具。


## trajectory line 52｜role=assistant


- 工具：`local_life_search_places`
- 参数：`{'location': {'city': '日喀则', 'province': '西藏'}, 'query': '药店 日喀则'}`


- 工具：`seed_finance_lookup`
- 参数：`{'query': '苹果公司 AAPL 美股 最新收盘价 涨跌幅 数据时间'}`


- 工具：`get_current_time`
- 参数：`{'format': 'human', 'timezone': 'Asia/Tokyo'}`


- 工具：`tool_search`
- 参数：`{'query': 'seed_legal_search'}`


## trajectory line 53｜role=tool


```xml
<local_life_search_places search_id="202611302229210EB9920669F83331C8C8" query="药店 日喀则" search_time="2026年11月30日22时29分星期一"><document reference_id="a" fetchable="false"><title>普帕尔仓(日喀则总店)</title><poi_id>7684258477007210548</poi_id><card_display>false</card_display><snippet># 普帕尔仓(日喀则总店)
## 基本信息
商家类型:购物;其他购物;其他购物<br>
商家地址:西藏自治区日喀则市桑珠孜区雪强路与嘎曲门塘路交叉口南40米<br>
商家位置:距日喀则市930米<br>
营业时间:周一至周日 09:30-22:00<br>
经营状态:正常营业<br>
商家电话:None<br>
## 周边设施
知名地标:距离扎什伦布寺1.32公里,距离神力时代广场1.54公里,距离扎什伦布寺-宗山小布达拉0.23公里<br>
公共设施:距离老影剧院停车场0.22公里<br>
附近公交站:距离夏鲁小寺庙站(公交站)0.08公里<br><br>
<br>

<image uri="https://p3-doubao-search-sign.byteimg.com/aweme-poi/default_shopping_v1.png~tplv-be4g95zd3a-image.jpeg?lk3s=feb11e32&x-expires=1811600962&x-signature=tPzss%2B4pXR%2FLZRh5gufFWdGx4Mk%3D" invisible="true"><pixel_size width="0" height="0" /></image></snippet></document><document reference_id="b" fetchable="false"><title>西藏日聚商行零售店</title><poi_id>7104521034245605379</poi_id><snippet># 西藏日聚商行零售店
## 基本信息
商家类型:购物;百货商超;超市便利<br>
商家地址:西藏自治区日喀则市桑珠孜区珠峰路35号<br>
商家位置:距日喀则市580米<br>
商圈信息:城南街道<br>
营业时间:周一至周日 09:30-24:00<br>
经营状态:正常营业<br>
商家电话:None<br>
## 周边设施
知名地标:距离扎什伦布寺1.31公里,距离神力时代广场0.46公里,距离扎什伦布寺-宗山小布达拉1.37公里<br>
公共设施:距离上海广场大酒店浦江酒家停车场0.05公里<br>
附近公交站:距离新华书店站(公交站)0.24公里<br><br>
<br>

<br>
<image uri="https://p11-doubao-search-sign.byteimg.com/tos-cn-i-0813/6e84122be41f460d9952288840a2872f~tplv-be4g95zd3a-image.jpeg?lk3s=feb11e32&x-expires=1811600962&x-signature=BsRmQUwQz3k6%2BGoZX8FQb2sMk9U%3D" invisible="true"><pixel_size width="0" height="0" /></image></snippet></document><document reference_id="c" fetchable="false"><title>东方红商店(珠峰东路店)</title><poi_id>7071095106647885865</poi_id><snippet># 东方红商店(珠峰东路店)
## 基本信息
商家类型:购物;百货商超;超市便利<br>
商家地址:西藏自治区日喀则市桑珠孜区珠峰东路西华医院北侧约40米<br>
商家位置:距日喀则市1.1公里<br>
商圈信息:青岛路<br>
营业时间:周一至周日 08:30-23:00<br>
经营状态:正常营业<br>
商家电话:None<br>
## 周边设施
知名地标:距离扎什伦布寺1.88公里,距离神力时代广场0.13公里,距离扎什伦布寺-宗山小布达拉1.69公里<br>
公共设施:距离俏夫人美发浴足-停车场0.05公里<br>
附近公交站:距离市人社局站(公交站)0.17公里<br><br>
<br>

<image uri="https://p3-doubao-search-sign.byteimg.com/aweme-poi/default_shopping_v1.png~tplv-be4g95zd3a-image.jpeg?lk3s=feb11e32&x-expires=1811600962&x-signature=tPzss%2B4pXR%2FLZRh5gufFWdGx4Mk%3D" invisible="true"><pixel_size width="0" height="0" /></image></snippet></document><document reference_id="d" fetchable="false"><title>来瑞超市</title><poi_id>7012208502735112206</poi_id><snippet># 来瑞超市
## 基本信息
商家类型:购物;百货商超;超市便利<br>
商家地址:西藏自治区日喀则市桑珠孜区龙江东路振康养生会所隔壁<br>
商家位置:距日喀则市2.5公里<br>
营业时间:周一至周日 09:00-24:00<br>
经营状态:正常营业<br>
商家电话:None<br>
## 周边设施
知名地标:距离神力时代广场1.65公里,距离扎西吉彩林2.09公里,距离贡觉林卡2.53公里<br>
公共设施:距离扉缦酒店日喀则龙江东路店停车场0.01公里<br>
附近公交站:距离公安安居站(公交站)0.56公里<br><br>
<br>

<br>
<image uri="https://p3-doubao-search-sign.byteimg.com/aweme-poi/default_shopping_v1.png~tplv-be4g95zd3a-image.jpeg?lk3s=feb11e32&x-expires=1811600962&x-signature=tPzss%2B4pXR%2FLZRh5gufFWdGx4Mk%3D" invisible="true"><pixel_size width="0" height="0" /></image></snippet></document><document reference_id="e" fetchable="false"><title>Lenle(日喀则神力广场店)</title><poi_id>7340163120847030326</poi_id><snippet># Lenle(日喀则神力广场店)
## 基本信息
商家类型:购物;百货商超;日用百货<br>
商家地址:西藏自治区日喀则市桑珠孜区珠峰中路与黑龙江中路交叉口神力广场3楼3F3004<br>
商家位置:距日喀则市1公里<br>
商圈信息:青岛路<br>
营业时间:周一至周日 10:00-21:00<br>
经营状态:正常营业<br>
人均消费:54元<br>
商家电话:16637743830<br>
## 周边设施
知名地标:距离扎什伦布寺1.80公里,距离神力时代广场0.05公里,距离扎什伦布寺-宗山小布达拉1.64公里<br>
公共设施:距离俏夫人美发浴足停车场0.09公里<br>
附近公交站:距离市人社局站(公交站)0.18公里<br><br>
<br>

<image uri="https://p3-doubao-search-sign.byteimg.com/tos-cn-i-hf2m9xxmck/bff4ce566a1e444f9b3391a2367fe318~tplv-be4g95zd3a-image.jpeg?lk3s=feb11e32&x-expires=1811600962&x-signature=ET5%2FbNiWm1Iq4mT8gv2T23KFe%2Fo%3D" invisible="true"><pixel_size width="0" height="0" /></image></snippet></document><document reference_id="f" fetchable="false"><title>佳勒超市</title><poi_id>7391050761032960009</poi_id><snippet># 佳勒超市
## 基本信息
商家类型:购物;百货商超;超市便利<br>
商家地址:西藏自治区日喀则市桑珠孜区边雄乡卫生院西侧约80米<br>
商家位置:距日喀则市17.6公里<br>
经营状态:正常营业<br>
商家电话:None<br><br>
<br>

<image uri="https://p3-doubao-search-sign.byteimg.com/aweme-poi/default_shopping_v1.png~tplv-be4g95zd3a-image.jpeg?lk3s=feb11e32&x-expires=1811600962&x-signature=tPzss%2B4pXR%2FLZRh5gufFWdGx4Mk%3D" invisible="true"><pixel_size width="0" height="0" /></image></snippet></document><document reference_id="g" fetchable="false"><title>上汽大通日喀则4S店</title><poi_id>7059189912175642637</poi_id><card_display>false</card_display><snippet># 上汽大通日喀则4S店
## 基本信息
商家类型:生活服务;汽车服务;汽车专卖<br>
商家地址:西藏自治区日喀则市桑珠孜区凯丰汽贸城内<br>
商家位置:距日喀则市3.3公里<br>
营业时间:周一至周日 00:00-24:00<br>
经营状态:正常营业<br>
人均消费:1000元<br>
商家电话:13678230020<br>
## 周边设施
知名地标:距离扎什伦布寺2.65公里,距离扎西吉彩林2.75公里,距离日喀则上海体育场2.41公里<br>
公共设施:距离珠峰文化创意产业园服务中心-立体停车场0.56公里<br>
附近公交站:距离达热瓦检测站(公交站)0.26公里<br><br>
<br>

<image uri="https://p3-doubao-search-sign.byteimg.com/tos-cn-i-hf2m9xxmck/cd11db3794454d6faa3ed4f0dc01834f~tplv-be4g95zd3a-image.jpeg?lk3s=feb11e32&x-expires=1811600962&x-signature=TjdIkGbK8%2FcqO46Rc6W0o1Yb5Es%3D" invisible="true"><pixel_size width="0" height="0" /></image><product id="1834235253824524">标题:【11月钜惠】大通大拿全系1000元订金礼;到手价:1000元;内容:大拿全系1000元购车款1份,综合优惠至高24000（不可抵扣车款）1份。</product><product id="1847121132100628">标题:【11月钜惠】大通皮卡系列1000元订金礼;到手价:1000元;内容:皮卡全系皮卡系列订金礼1份,增换购补贴至高10000元1份。</product><product id="1882663689148436">标题:【11月钜惠】大通27款大拿系列新车1000元订金礼;到手价:1000元;内容:大拿全系1000元购车款1份,新车综合优惠（不可抵扣车款）1份。</product><product id="1834631461698584">标题:【11月钜惠】大通新途轻客全系1000元订金礼;到手价:1000元;内容:大通新途轻客全系1000元购车款1份,综合优惠至高50000（不可抵扣车款）1份。</product><product id="1871218809129019">标题:【指定专属优惠】大通V80原厂宿营车指定优惠 1000元订金;到手价:1000元;内容:V80原厂宿营车1000元购车款1份,指定车架号优惠1份。</product><product id="1834627969390602">标题:【11月钜惠】大通MPV全系1000元订金礼;到手价:1000元;内容:大通MPV全系1000元购车款1份,综合优惠至高30000元（不可抵扣车款）1份。</product></snippet></document><document reference_id="h" fetchable="false"><title>积芒·MATAS (日喀则神力广场店)</title><poi_id>7433227661733791744</poi_id><snippet># 积芒·MATAS (日喀则神力广场店)
## 基本信息
商家类型:购物;美妆个护;美妆集合<br>
商家地址:西藏自治区日喀则市桑珠孜区珠峰路神力时代广场一楼1025号商铺<br>
商家位置:距日喀则市960米<br>
商圈信息:城南街道<br>
营业时间:周一至周日 10:00-22:00<br>
经营状态:正常营业<br>
商家评分:4.6<br>
好评率:好评率100%<br>
人均消费:71元<br>
商家电话:19961519520<br>
## 周边设施
知名地标:距离扎什伦布寺1.76公里,距离神力时代广场0.02公里,距离扎什伦布寺-宗山小布达拉1.60公里<br>
公共设施:距离达热瓦大酒店-停车场0.10公里<br>
附近公交站:距离市人社局站(公交站)0.17公里<br><br>
<br>

## 用户评价
1. 【装修独特】1人提及:从进门一刻起就被这里的优雅环境所吸引，独特的装修风格令人用餐心情愉悦，极力推荐！;
2. 【性价比高】1人提及:服务好价格实惠 各种品种都有 下次买东西就来他们家 姐姐还主动免费帮我老婆修了眉毛 吵架赞;
3. 【交通方便】1人提及:取货方便，交通便利;

### 好评
1. 评论内容:🛍店铺种类：品种很好，
🧡服务：美女导购人超级温柔，特别细心，有耐心，有责任心，不会给我推荐我不合适了;评论时间:2025年08月21日
2. 评论内容:特别特别特别特别特别特别特别特别特别特别特别特别特别特别特别特别特别特别特别特别特别特别特别的好用;评论时间:2025年10月08日
3. 评论内容:服务好价格实惠 各种品种都有 下次买东西就来他们家 姐姐还主动免费帮我老婆修了眉毛 吵架赞;评论时间:2025年08月04日
4. 评论内容:从进门一刻起就被这里的优雅环境所吸引，独特的装修风格令人用餐心情愉悦，极力推荐！;评论时间:2025年08月05日
5. 评论内容:服务很好 价格实惠下次还来 还可以免费修眉毛 化妆 小姐姐化妆很好看 服务也好;评论时间:2025年08月04日
6. 评论内容:店里面种类很多 价格也很优惠  服务也超级好 下次还来你们家买东西;评论时间:2025年08月04日
7. 评论内容:位置在神力一楼，很好找，价格也很便宜，下次买东西会再来的;评论时间:2025年08月24日
8. 评论内容:位置挺好找的，在神力商场一楼，有很多名品小样，值得逛一逛;评论时间:2025年04月24日

<br>
<image uri="https://p26-doubao-search-sign.byteimg.com/tos-cn-i-hf2m9xxmck/002b30a10e6d4d8a859e9e0500a5cd71~tplv-be4g95zd3a-image.jpeg?lk3s=feb11e32&x-expires=1811600962&x-signature=U7VfEdLkeW2zL5HybHuh5KjMJdg%3D" invisible="true"><pixel_size width="0" height="0" /></image><product id="1856642278370336">标题:DHC橄榄润唇膏;到手价:49元;到店自提·非邮寄;内容:DHC橄榄润唇膏DHC橄榄润唇膏1份。</product><product id="1856643825343498">标题:雅漾保湿补水喷雾300ml;到手价:76元;到店自提·非邮寄;内容:雅漾保湿补水喷雾雅漾保湿补水喷雾300ml1份。</product><product id="1856715992326163">标题:兰蔻肌底焕亮眼霜20ml;到手价:338元;到店自提·非邮寄;内容:眼霜兰蔻肌底焕亮眼霜20ml1份。</product><product id="1856644055620650">标题:科颜氏高保湿面霜 补水保湿125ml;到手价:398元;到店自提·非邮寄;内容:科颜氏高保湿面霜科颜氏高保湿面霜125ml1份。</product><product id="1856644699230267">标题:雅顿绿茶身体乳 蜜滴香氛身体乳 500ml;到手价:98元;到店自提·非邮寄;内容:雅顿绿茶身体乳雅顿绿茶身体乳500ml1份。</product><product id="1856720105628684">标题:敷尔佳面膜 5片;到手价:79元;到店自提·非邮寄;内容:面膜敷尔佳面膜1份。</product><product id="1855451417968640">标题:500元代金券【全场通用】;到手价:450元;到店使用;</product><product id="1856639534166020">标题:兰蔻唇膏口红 196/200;到手价:298元;到店自提·非邮寄;内容:兰蔻唇膏口红兰蔻唇膏口红 1961份,兰蔻唇膏口红 2001份。</product><product id="1856637397148700">标题:雅诗兰黛红石榴洁面（新版）;到手价:218元;到店自提·非邮寄;内容:洗面奶雅诗兰黛红石榴洁面（新版）1份。</product><product id="1856716266224649">标题:雅诗兰黛小棕瓶眼霜15ml;到手价:298元;到店自提·非邮寄;内容:眼霜雅诗兰黛小棕瓶眼霜15ml1份。</product><product id="1856639443017747">标题:兰蔻大粉水400ml;到手价:268元;到店自提·非邮寄;内容:水兰蔻大粉水400ml1份。</product><product id="1856642087272458">标题:LANEIGE 兰芝保湿修护睡眠唇膜;到手价:89元;到店自提·非邮寄;内容:兰芝保湿修护睡眠唇膜LANEIGE 兰芝保湿修护睡眠唇膜1份。</product><product id="1856643854600196">标题:雅诗兰黛智妍胶原霜75ml;到手价:790元;到店自提·非邮寄;内容:雅诗兰黛智妍胶原霜雅诗兰黛智妍胶原霜75ml1份。</product><product id="1856636709647419">标题:杨树林 明彩粉光轻垫粉底液12g(粉气垫)B10 #B20#;到手价:498元;到店自提·非邮寄;内容:粉底液明彩粉光轻垫粉底液12g(粉气垫)B101份,明彩粉光轻垫粉底液12g(粉气垫)B201份。</product><product id="1856638868673593">标题:雅诗兰黛保湿莹润柔肤水400ml;到手价:338元;到店自提·非邮寄;内容:柔肤水雅诗兰黛保湿莹润柔肤水400ml1份。</product><product id="1856635613388819">标题:NARS经典大白饼（透明色）;到手价:290元;到店自提·非邮寄;内容:粉饼纳斯经典大白饼（透明色）1份。</product><product id="1856639362165787">标题:雅诗兰黛微精华原生液/微精华樱花水   200ml;到手价:868元;到店自提·非邮寄;内容:水雅诗兰黛微精华原生液200ml1份,雅诗兰黛微精华樱花水200ml1份。</product></snippet></document><document reference_id="i" fetchable="false"><title>美惠芳舍美人计(科技路店)</title><poi_id>6922937826791147528</poi_id><snippet># 美惠芳舍美人计(科技路店)
## 基本信息
商家类型:购物;美妆个护;护肤洗护<br>
商家地址:西藏自治区日喀则市桑珠孜区科技路神湖花园-二区西南侧约50米<br>
商家位置:距日喀则市990米<br>
商圈信息:城南街道<br>
营业时间:周一至周日 10:00-22:00<br>
经营状态:正常营业<br>
人均消费:84元<br>
商家电话:0892-8952188|15189946875<br>
## 周边设施
知名地标:距离扎什伦布寺1.70公里,距离神力时代广场0.35公里,距离扎什伦布寺-宗山小布达拉1.75公里<br>
公共设施:距离中国移动(中心店)-地上停车场0.19公里<br>
附近公交站:距离市人社局站(公交站)0.51公里<br><br>
<br>

## 用户评价
1. 【舒适】1人提及:而且店内环境舒适，干净整洁，购物体验非常愉悦。;

### 好评
1. 评论内容:店员服务热情周到，有问题都及时解决，店员还主动帮忙修眉，店内环境舒适，下次还会继续光顾！;评论时间:2025年06月06日
2. 评论内容:物美价廉，服务超赞，店内环境舒适，众里寻他千百度，终于寻到这家店铺，真心不错🥰🥰🥰;评论时间:2025年06月06日
3. 评论内容:网上团的卷，去拿，店里的小姐姐很热情，顺便逛了一圈品种很多，以后有需要就认准她家了;评论时间:2025年06月08日
4. 评论内容:品类很多，折扣力度也大，店员也特别热情，特别好的一次购物体验，下次还会回购;评论时间:2025年06月07日

<br>
<image uri="https://p11-doubao-search-sign.byteimg.com/tos-cn-i-hf2m9xxmck/9953146ed56f49289801617d61858259~tplv-be4g95zd3a-image.jpeg?lk3s=feb11e32&x-expires=1811600962&x-signature=pdl87OYycdlu0IWemoi8sJyDuvc%3D" invisible="true"><pixel_size width="0" height="0" /></image><product id="1817942436589600">标题:【1mm超薄】爆款单品-丽芙千华卫生护垫-20片;原价:9元;到手价:6.9元;到店自提·非邮寄;内容:丽芙千华卫生护垫MM（卫生护垫）*20片1份。</product><product id="1860624388382739">标题:持妆不脱|BABI清透柔焦定妆喷雾（水粉面沙）120ml【春季焕新】;到手价:32元;到店自提·非邮寄;内容:BABIBABI清透柔焦定妆喷雾（水粉面沙）120ml1份。</product><product id="1848572999235639">标题:【500g 三瓶】丽芙千华姜养3瓶组|看得见的丝滑 ;原价:119元;到手价:109元;到店自提·非邮寄;内容:丽芙千华姜养系列⾸乌⽣姜洗发乳—500g1份,茶籽⽣姜去屑洗发乳—500g1份,人参生姜洗发乳—500g1份等。</product><product id="1817943332033577">标题:30元代金券| 指定品牌可用;到手价:25元;到店使用;</product><product id="1817943402086451">标题:300元代金券 | 护肤品专享代金券;到手价:234元;到店使用;</product><product id="1866790644769817">标题:【四选一】丽芙千华 MM 系列卫生巾｜棉柔面层 久坐不闷;到手价:13元;到店自提·非邮寄;内容:丽芙千华卫生巾MM卫生巾（超薄超长夜用）*4片1份,MM卫生巾（夜用290M）*8片1份,MM卫生巾（日用245M）*8片1份等。</product><product id="1854367133604905">标题:垂顺丝滑+防脱固发|海瑟薇洗发水体验装2包【开学季特惠】;到手价:9元;到店自提·非邮寄;内容:海瑟薇洗发水体验装海瑟薇垂顺丝滑洗发水1份,海瑟薇防脱固发洗发水1份。</product><product id="1817945460617257">标题:100元代金券 | 护肤品专享;到手价:78元;到店使用;</product><product id="1860542350050313">标题:【1盒】自然堂喜马拉雅面膜 | 雪莲舒缓 深层补水;到手价:9.9元;到店自提·非邮寄;内容:自然堂自然堂雪域百合补水面膜26mL 5片装1份。</product><product id="1860241659624500">标题:100元代金券;到手价:95元;到店使用;</product><product id="1830275727518745">标题:【面护级洗护三瓶】丽芙千华香氛洗护系列任选三瓶｜精细呵护 持久留香;原价:169元;到手价:119元;到店自提·非邮寄;内容:香氛洗发水修护防断香氛洗发乳1份,去屑净爽香氛洗发乳1份,控油蓬松香氛洗发乳1份等。</product><product id="1825930160770067">标题:【面护级洗护】丽芙千华香氛洗护系列任选一瓶｜精细呵护 持久留香;到手价:69元;到店自提·非邮寄;内容:丽芙千华香氛洗发乳修护防断香氛洗发乳1份,去屑净爽香氛洗发乳1份,控油蓬松香氛洗发乳1份等。</product><product id="1861970715252768">标题:【面护级洗护两瓶】丽芙千华香氛洗护系列｜精细呵护 持久留香;到手价:89元;到店自提·非邮寄;内容:丽芙千华香氛洗发乳修护防断香氛洗发乳1份,去屑净爽香氛洗发乳1份,控油蓬松香氛洗发乳1份等。</product><product id="1847315505562660">标题:【200g】丽芙千华姜养护发乳｜抚平毛躁 改善干枯;到手价:36.8元;到店自提·非邮寄;内容:丽芙千华丽芙千华姜养护发乳200g1份。</product><product id="1835338682572828">标题:【50g】婉丝水感倍护隔离防晒乳｜水感质地 高倍防晒;到手价:79元;到店自提·非邮寄;内容:婉丝水感倍护防晒乳婉丝水感倍护隔离防晒乳SPF50PA+++1份。</product><product id="1816138548584506">标题:【3件套】丽芙千华姜养洗护2瓶洗发水+护发乳 | 深层滋润 柔顺发丝;原价:139.9元;到手价:109元;到店自提·非邮寄;内容:丽芙千华姜养系列 首乌生姜固发洗发乳 500g1份,茶籽生姜去屑洗发乳 500g1份,人参生姜营养洗发乳 500g1份等。</product></snippet></document></local_life_search_places>
```


## trajectory line 145｜role=tool


```xml
<local_life_search_places search_id="20261130230218CD4450D8E66C669CE774" query="药房 日喀则 桑珠孜区" search_time="2026年11月30日23时2分星期一"><document reference_id="j" fetchable="false"><title>西藏日聚商行零售店</title><poi_id>7104521034245605379</poi_id><snippet># 西藏日聚商行零售店
## 基本信息
商家类型:购物;百货商超;超市便利<br>
商家地址:西藏自治区日喀则市桑珠孜区珠峰路35号<br>
商家位置:距桑珠孜区2.2公里<br>
商圈信息:城南街道<br>
营业时间:周一至周日 09:30-24:00<br>
经营状态:正常营业<br>
商家电话:None<br>
## 周边设施
知名地标:距离扎什伦布寺1.31公里,距离神力时代广场0.46公里,距离扎什伦布寺-宗山小布达拉1.37公里<br>
公共设施:距离上海广场大酒店浦江酒家停车场0.05公里<br>
附近公交站:距离新华书店站(公交站)0.24公里<br><br>
<br>

<br>
<image uri="https://p3-doubao-search-sign.byteimg.com/tos-cn-i-0813/6e84122be41f460d9952288840a2872f~tplv-be4g95zd3a-image.jpeg?lk3s=feb11e32&x-expires=1811602940&x-signature=ZqmJ9PKhg6vZwLp6qlDYtYVeTdE%3D" invisible="true"><pixel_size width="0" height="0" /></image></snippet></document><document reference_id="k" fetchable="false"><title>来瑞超市</title><poi_id>7012208502735112206</poi_id><snippet># 来瑞超市
## 基本信息
商家类型:购物;百货商超;超市便利<br>
商家地址:西藏自治区日喀则市桑珠孜区龙江东路振康养生会所隔壁<br>
商家位置:距桑珠孜区840米<br>
营业时间:周一至周日 09:00-24:00<br>
经营状态:正常营业<br>
商家电话:None<br>
## 周边设施
知名地标:距离神力时代广场1.65公里,距离扎西吉彩林2.09公里,距离贡觉林卡2.53公里<br>
公共设施:距离扉缦酒店日喀则龙江东路店停车场0.01公里<br>
附近公交站:距离公安安居站(公交站)0.56公里<br><br>
<br>

<br>
<image uri="https://p3-doubao-search-sign.byteimg.com/aweme-poi/default_shopping_v1.png~tplv-be4g95zd3a-image.jpeg?lk3s=feb11e32&x-expires=1811602940&x-signature=RwGi3dQITuz4ep8MbSyEMwoVErM%3D" invisible="true"><pixel_size width="0" height="0" /></image></snippet></document><document reference_id="l" fetchable="false"><title>乐亿家超市</title><poi_id>7518721947513915455</poi_id><snippet># 乐亿家超市
## 基本信息
商家类型:购物;百货商超;超市便利<br>
商家地址:西藏自治区日喀则市桑珠孜区上海南路万瑞建材市场商品房127-128号<br>
商家位置:距桑珠孜区2.2公里<br>
营业时间:周一至周日 09:00-23:00<br>
经营状态:正常营业<br>
商家电话:13870184288<br>
## 周边设施
知名地标:距离日喀则龙园2.94公里,距离青岛公园2.18公里,距离日喀则站2.04公里<br>
附近公交站:距离焊接城(公交站)0.15公里<br><br>
<br>

<image uri="https://p26-doubao-search-sign.byteimg.com/tos-cn-i-z8xcgbxknh/7930107db17824bc7b13d1ac41f7d5a2~tplv-be4g95zd3a-image.jpeg?lk3s=feb11e32&x-expires=1811602940&x-signature=C4fPRGLFo9vEeH8J2tX9W%2BsRDzg%3D" invisible="true"><pixel_size width="0" height="0" /></image><product id="1865152801818668">标题:100元代金券;到手价:98元;到店使用;</product></snippet></document><document reference_id="m" fetchable="false"><title>芳惠超市</title><poi_id>7379830326396192807</poi_id><snippet># 芳惠超市
## 基本信息
商家类型:购物;百货商超;超市便利<br>
商家地址:西藏自治区日喀则市桑珠孜区城南街道从林装饰工程有限公司对面<br>
商家位置:距桑珠孜区1.9公里<br>
营业时间:周一至周日 08:00-23:30<br>
经营状态:正常营业<br>
商家电话:13908925381<br>
## 周边设施
知名地标:距离日喀则龙园2.60公里,距离青岛公园1.82公里,距离日喀则站2.08公里<br>
公共设施:距离西藏日喀则市桑珠孜区人民医院停车场0.85公里<br>
附近公交站:距离市残联(公交站)0.35公里<br><br>
<br>

<image uri="https://p11-doubao-search-sign.byteimg.com/tos-cn-i-z8xcgbxknh/a8afb377278a1bf3e2480c6ba6625922~tplv-be4g95zd3a-image.jpeg?lk3s=feb11e32&x-expires=1811602940&x-signature=ZnqX%2BU27lw2Qv8tAZrI4kH26u8k%3D" invisible="true"><pixel_size width="0" height="0" /></image><product id="1879937593189416">标题:200元代金券;到手价:186元;到店使用;</product></snippet></document><document reference_id="n" fetchable="false"><title>可优超市(黑龙江南路店)</title><poi_id>6899930725257070599</poi_id><snippet># 可优超市(黑龙江南路店)
## 基本信息
商家类型:购物;百货商超;超市便利<br>
商家地址:西藏自治区日喀则市桑珠孜区黑龙江南路卡热林163号普布私人房(区人民医院旁边)<br>
商家位置:距桑珠孜区870米<br>
营业时间:周一至周日 08:00-23:00<br>
经营状态:正常营业<br>
商家电话:15608921296<br>
## 周边设施
知名地标:距离神力时代广场2.88公里,距离扎西吉彩林2.44公里,距离日喀则上海体育场2.72公里<br>
公共设施:距离西藏日喀则市桑珠孜区人民医院停车场0.14公里<br>
附近公交站:距离市宣传部(公交站)0.26公里<br><br>
<br>

<br>
<image uri="https://p3-doubao-search-sign.byteimg.com/aweme-poi/default_shopping_v1.png~tplv-be4g95zd3a-image.jpeg?lk3s=feb11e32&x-expires=1811602940&x-signature=RwGi3dQITuz4ep8MbSyEMwoVErM%3D" invisible="true"><pixel_size width="0" height="0" /></image></snippet></document><document reference_id="o" fetchable="false"><title>圣露茶行(龙江路店)</title><poi_id>7294865704837187634</poi_id><snippet># 圣露茶行(龙江路店)
## 基本信息
商家类型:购物;日用商超;茶叶店<br>
商家地址:西藏自治区日喀则市桑珠孜区吉林南路与龙江路交叉口西南40米<br>
商家位置:距桑珠孜区670米<br>
经营状态:正常营业<br>
商家电话:0892-8355588|13298921712<br>
## 周边设施
知名地标:距离扎什伦布寺2.77公里,距离神力时代广场1.42公里,距离扎什伦布寺-宗山小布达拉2.96公里<br>
公共设施:距离日喀则朝日宫廷酒店-地上停车场0.12公里<br>
附近公交站:距离公安安居站(公交站)0.35公里<br><br>
<br>

<br>
<image uri="https://p3-doubao-search-sign.byteimg.com/aweme-poi/default_shopping_v1.png~tplv-be4g95zd3a-image.jpeg?lk3s=feb11e32&x-expires=1811602940&x-signature=RwGi3dQITuz4ep8MbSyEMwoVErM%3D" invisible="true"><pixel_size width="0" height="0" /></image></snippet></document><document reference_id="p" fetchable="false"><title>边珠超市</title><poi_id>7455487777438713865</poi_id><snippet># 边珠超市
## 基本信息
商家类型:购物;百货商超;超市便利<br>
商家地址:西藏自治区日喀则市桑珠孜区文兴路与同启路交叉口西北360米<br>
商家位置:距桑珠孜区6.4公里<br>
经营状态:正常营业<br>
## 周边设施
知名地标:距离樟木新区2.88公里<br><br>
<br>

<image uri="https://p3-doubao-search-sign.byteimg.com/aweme-poi/default_shopping_v1.png~tplv-be4g95zd3a-image.jpeg?lk3s=feb11e32&x-expires=1811602940&x-signature=RwGi3dQITuz4ep8MbSyEMwoVErM%3D" invisible="true"><pixel_size width="0" height="0" /></image></snippet></document><document reference_id="q" fetchable="false"><title>爱婴堡母婴店(西藏日喀则扎德西路店)</title><poi_id>7104073754694813729</poi_id><snippet># 爱婴堡母婴店(西藏日喀则扎德西路店)
## 基本信息
商家类型:购物;亲子购物;孕婴用品<br>
商家地址:西藏自治区日喀则市桑珠孜区扎德西路德勒林4013号<br>
商家位置:距桑珠孜区3.5公里<br>
营业时间:周一至周日 09:00-23:00<br>
经营状态:正常营业<br>
人均消费:33元<br>
商家电话:17889322658|17889322698<br>
## 周边设施
知名地标:距离扎什伦布寺1.69公里,距离神力时代广场2.95公里,距离扎什伦布寺-宗山小布达拉2.81公里<br>
公共设施:距离停车场0.50公里<br>
附近公交站:距离德勒三组站(公交站)0.07公里<br><br>
<br>

<br>
<image uri="https://p11-doubao-search-sign.byteimg.com/tos-cn-i-hf2m9xxmck/80ed62fd5dad41b9ab127ea3f0372f84~tplv-be4g95zd3a-image.jpeg?lk3s=feb11e32&x-expires=1811602940&x-signature=%2FfVk8SC6q2BkPyFw3gv866%2B7MwY%3D" invisible="true"><pixel_size width="0" height="0" /></image></snippet></document><document reference_id="r" fetchable="false"><title>佳勒超市</title><poi_id>7391050761032960009</poi_id><snippet># 佳勒超市
## 基本信息
商家类型:购物;百货商超;超市便利<br>
商家地址:西藏自治区日喀则市桑珠孜区边雄乡卫生院西侧约80米<br>
商家位置:距桑珠孜区16.9公里<br>
经营状态:正常营业<br>
商家电话:None<br><br>
<br>

<image uri="https://p3-doubao-search-sign.byteimg.com/aweme-poi/default_shopping_v1.png~tplv-be4g95zd3a-image.jpeg?lk3s=feb11e32&x-expires=1811602940&x-signature=RwGi3dQITuz4ep8MbSyEMwoVErM%3D" invisible="true"><pixel_size width="0" height="0" /></image></snippet></document><document reference_id="s" fetchable="false"><title>祥意超市</title><poi_id>6874499583884396547</poi_id><snippet># 祥意超市
## 基本信息
商家类型:购物;百货商超;超市便利<br>
商家地址:西藏自治区日喀则市桑珠孜区仁布中路70-1号(普琼私人房)<br>
商家位置:距桑珠孜区3.3公里<br>
商圈信息:青岛路<br>
营业时间:周一至周日 06:30-22:00<br>
经营状态:正常营业<br>
商家电话:18735131758|18942396561<br>
## 周边设施
知名地标:距离扎什伦布寺1.70公里,距离神力时代广场1.20公里,距离扎什伦布寺-宗山小布达拉0.78公里<br>
公共设施:距离仁布南路-路侧停车场0.13公里<br>
附近公交站:距离嘎久美达路(公交站)0.16公里<br><br>
<br>

<br>
<image uri="https://p3-doubao-search-sign.byteimg.com/aweme-poi/default_shopping_v1.png~tplv-be4g95zd3a-image.jpeg?lk3s=feb11e32&x-expires=1811602940&x-signature=RwGi3dQITuz4ep8MbSyEMwoVErM%3D" invisible="true"><pixel_size width="0" height="0" /></image></snippet></document></local_life_search_places>
```
