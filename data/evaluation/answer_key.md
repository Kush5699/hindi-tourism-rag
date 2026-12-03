# Hindi tourism RAG: answer key and source evidence

150 questions, all written in Hindi using Devanagari: 3 original samples, 120 document-coverage questions, 17 challenge questions, and 10 abstention questions.

These are assistant-curated draft reference answers grounded in the supplied corpus. They require independent human review before research reporting. Historical source statements are not verified current travel facts. Equivalent correct Hindi wording is acceptable.

Line numbers are 1-based physical text lines, not the numeric ranges in the filenames. The JSONL also stores the exact quoted evidence. Source spans are known positives, not exhaustive chunk relevance judgments. Never include this key or the query files in the retrieval index.

Of the 150 questions, 139 are answerable, one requires clarification, and ten require abstention. The challenge set includes multi-document synthesis and comparison, evidence conflicts, boundary-spanning questions, and ambiguity handling.

## Q001: कोटमसर की प्राकृतिक गुफाओं के बारे में विवरण दो ?

Type: `description` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** दस्तावेज़ के अनुसार कोटमसर की प्राकृतिक गुफाएँ जगदलपुर से 30 किलोमीटर दूर हैं और लंबाई 4500 मीटर बताई गई है। चूनापत्थर के घुलने और जमने से स्टलेगटाइट, स्टलेगमाइट तथा ड्रपिस्टोन संरचनाएँ बनी हैं। डॉ. शंकर तिवारी ने पहली बार गुफा का वर्णन किया था। इसमें छोटे पोखर और जन्म से अंधी छोटी मछलियाँ होने का वर्णन है।

**Evidence:**

- [mor-201-250-posn-name.txt](../corpus/tourism_hindi/mor-201-250-posn-name.txt), physical lines 2-11.

## Q002: पेरियार वन्यजीव अभ्यारण्य में कौनसे पशुओं का  वास है ?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** हाथी, हरिण, बाघ और लघु पुच्छ वानर आदि पाए जाते हैं। नौका-विहार के दौरान तट के घास के मैदानों में हाथियों के झुंड दिखाई देते हैं।

**Evidence:**

- [mor-651-700-posn-name.txt](../corpus/tourism_hindi/mor-651-700-posn-name.txt), physical lines 30-34.

## Q003: किन्नौर के मुख्य बाजारों का विवरण दो और उनमे मिलने वाली वस्तुओं के बारे में बताओ ?

Type: `shopping` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** सांगला बाजार बस अड्डे और लोक निर्माण विभाग के बंगले के सामने है। रिकांगपिओ का बाजार बड़ा और खरीदारी का मुख्य केंद्र है। चिनी और कल्पा में छोटे बाजार हैं। स्थानीय खरीदारी में ऊनी वस्त्र और सूखे मेवे महत्वपूर्ण हैं।

**Evidence:**

- [mor-1201-1250-posn-name.txt](../corpus/tourism_hindi/mor-1201-1250-posn-name.txt), physical lines 19-19.
- [mor-1201-1250-posn-name.txt](../corpus/tourism_hindi/mor-1201-1250-posn-name.txt), physical lines 26-33.

## Q004: हरिद्वार को गंगाद्वार क्यों कहा जाता है?

Type: `explanation` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** हरिद्वार में गंगा पर्वतीय क्षेत्र छोड़कर समतल भूमि में प्रवेश करती है, इसलिए इसे गंगाद्वार कहते हैं।

**Evidence:**

- [mor-1-50-posn-name.txt](../corpus/tourism_hindi/mor-1-50-posn-name.txt), physical lines 12-13.

## Q005: अयोध्या, उज्जैन और मथुरा किन नदियों के तट पर स्थित हैं?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** अयोध्या सरयू, उज्जैन शिप्रा या क्षिप्रा और मथुरा यमुना के तट पर स्थित हैं।

**Evidence:**

- [mor-1-50-posn-name.txt](../corpus/tourism_hindi/mor-1-50-posn-name.txt), physical lines 24-27.
- [mor-1-50-posn-name.txt](../corpus/tourism_hindi/mor-1-50-posn-name.txt), physical lines 35-35.

## Q006: गढ़ मुक्तेश्वर का बद्रीनाथ मंदिर सामान्यतः कब खुलता है और किस अवसर पर दिन भर खुला रहता है?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** सामान्यतः आरती के समय; वर्ष में एक बार अक्षय तृतीया पर परशुराम जयंती के दिन दिन भर खुलता है।

**Evidence:**

- [mor-51-100-posn-name.txt](../corpus/tourism_hindi/mor-51-100-posn-name.txt), physical lines 8-10.

## Q007: गढ़ मुक्तेश्वर के मेले में आने वाले और सामान्य दिनों में आने वाले यात्रियों के ठहरने की व्यवस्था में क्या अंतर बताया गया है?

Type: `comparison` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** मेले के अधिकांश श्रद्धालु टेंटों में ठहरते हैं, जबकि सामान्य दिनों में यात्री ब्रज घाट के आसपास की धर्मशालाओं में ठहरते हैं।

**Evidence:**

- [mor-51-100-posn-name.txt](../corpus/tourism_hindi/mor-51-100-posn-name.txt), physical lines 39-40.

## Q008: दस्तावेज़ के अनुसार दिल्ली से हस्तिनापुर बस द्वारा कैसे पहुँचा जा सकता है और दूरी कितनी है?

Type: `travel_planning` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** कश्मीरी गेट से मेरठ की बस लेकर, मेरठ से हस्तिनापुर की बस मिलती है; दिल्ली से दूरी लगभग 105 किलोमीटर है।

**Evidence:**

- [mor-101-150-posn-name.txt](../corpus/tourism_hindi/mor-101-150-posn-name.txt), physical lines 1-4.

## Q009: तिजारा में किस तीर्थंकर की आराधना होती है और सफेद संगमरमर की मूर्ति कब प्राप्त हुई थी?

Type: `historical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** आठवें तीर्थंकर श्री चन्द्र प्रभु की आराधना होती है; सफेद संगमरमर की मूर्ति 16 अगस्त 1956 को खुदाई में मिली थी।

**Evidence:**

- [mor-101-150-posn-name.txt](../corpus/tourism_hindi/mor-101-150-posn-name.txt), physical lines 48-50.

## Q010: तिजारा में विशेष कार्यक्रम वर्ष में किन दो अवसरों पर होते हैं और श्रद्धालुओं के लिए कितने कमरों की धर्मशाला है?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** फाल्गुन सप्तमी और श्रावण शुक्ल दशमी पर कार्यक्रम होते हैं; धर्मशाला में 300 कमरे हैं।

**Evidence:**

- [mor-151-200-posn-name.txt](../corpus/tourism_hindi/mor-151-200-posn-name.txt), physical lines 25-27.

## Q011: तीरथगढ़ जलप्रपात किस नदी पर है और पानी लगभग कितनी ऊँचाई से गिरता है?

Type: `numerical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** मुंगाबहार नदी पर स्थित इस जलप्रपात का पानी लगभग 300 फीट नीचे सीढ़ीनुमा प्राकृतिक संरचनाओं पर गिरता है।

**Evidence:**

- [mor-151-200-posn-name.txt](../corpus/tourism_hindi/mor-151-200-posn-name.txt), physical lines 33-36.

## Q012: कोटमसर गुफा में स्टलेग्टाइट, स्टलेग्माइट और ड्रपिस्टोन संरचनाओं में क्या अंतर बताया गया है?

Type: `comparison` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** छत से लटकती संरचनाएँ स्टलेग्टाइट, जमीन से ऊपर उठते स्तंभ स्टलेग्माइट और छत तथा जमीन को मिलाने वाले बड़े स्तंभ ड्रपिस्टोन कहलाते हैं।

**Evidence:**

- [mor-201-250-posn-name.txt](../corpus/tourism_hindi/mor-201-250-posn-name.txt), physical lines 4-6.

## Q013: बारसूर के बत्तीसा मंदिर का नाम किस विशेषता से जुड़ा है और उसका निर्माण किसने कराया था?

Type: `historical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** यह बत्तीस स्तंभों पर खड़ा है; गुण्डमहादेवी ने सोमेश्वर देव के शासनकाल में इसका निर्माण कराया था।

**Evidence:**

- [mor-201-250-posn-name.txt](../corpus/tourism_hindi/mor-201-250-posn-name.txt), physical lines 42-44.

## Q014: चित्रकोट जलप्रपात किस नदी पर है, जगदलपुर से कितनी दूर है और उसे किस उपनाम से जाना जाता है?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** इन्द्रावती नदी पर, जगदलपुर से 40 किलोमीटर दूर; इसे बस्तर का नियाग्रा कहा जाता है।

**Evidence:**

- [mor-251-300-posn-name.txt](../corpus/tourism_hindi/mor-251-300-posn-name.txt), physical lines 36-38.

## Q015: के. के. रेलवे लाइन की यात्रा पर खाने-पीने का सामान साथ ले जाने की सलाह क्यों दी गई है?

Type: `explanation` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** दस्तावेज़ के अनुसार इस रेल यात्रा में खाने-पीने की सामग्री नहीं मिलती, इसलिए पर्याप्त सामग्री साथ ले जानी चाहिए।

**Evidence:**

- [mor-251-300-posn-name.txt](../corpus/tourism_hindi/mor-251-300-posn-name.txt), physical lines 31-32.

## Q016: दमन के मोटी दमन और नानी दमन भागों को कौन-सी नदी अलग करती है?

Type: `factoid` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** दमनगंगा नदी मोटी दमन और नानी दमन को अलग करती है।

**Evidence:**

- [mor-301-350-posn-name.txt](../corpus/tourism_hindi/mor-301-350-posn-name.txt), physical lines 30-31.

## Q017: दमन के देविका बीच और जैमपोरे बीच की विशेषताओं में क्या अंतर बताया गया है?

Type: `comparison` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** देविका बीच में बच्चों के लिए पार्क और सुविधाएँ हैं; नानी दमन का जैमपोरे बीच शांत पिकनिक स्थल और तैराकी के लिए उपयुक्त बताया गया है।

**Evidence:**

- [mor-301-350-posn-name.txt](../corpus/tourism_hindi/mor-301-350-posn-name.txt), physical lines 38-44.

## Q018: दस्तावेज़ के अनुसार दमन और दीव जाने का उपयुक्त मौसम कौन-सा है तथा उनके निकटतम रेलवे स्टेशन कौन-से हैं?

Type: `travel_planning` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** अक्टूबर से मई; दमन का निकटतम स्टेशन वापी और दीव का दिलवाड़ा बताया गया है।

**Evidence:**

- [mor-351-400-posn-name.txt](../corpus/tourism_hindi/mor-351-400-posn-name.txt), physical lines 2-9.

## Q019: चित्तौड़ का कालिका माता मंदिर मूलतः किस देवता का मंदिर था और उसे किस काल का माना गया है?

Type: `historical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** मूलतः सूर्य मंदिर था; अभिलेखीय प्रमाण के आधार पर आठवीं शताब्दी के प्रारंभिक काल का माना गया है।

**Evidence:**

- [mor-351-400-posn-name.txt](../corpus/tourism_hindi/mor-351-400-posn-name.txt), physical lines 31-32.

## Q020: समाधीश्वर मंदिर को मोकल का मंदिर क्यों कहा जाता है?

Type: `explanation` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** 1428 ईस्वी की प्रशस्ति के अनुसार महाराजा मोकल ने इसका जीर्णोद्धार कराया था, इसलिए इसे मोकल का मंदिर भी कहते हैं।

**Evidence:**

- [mor-401-450-posn-name.txt](../corpus/tourism_hindi/mor-401-450-posn-name.txt), physical lines 20-22.

## Q021: आहड़ के प्राचीन नाम क्या बताए गए हैं और नौवीं-दसवीं शताब्दी में यह किस संप्रदाय का प्रमुख केंद्र था?

Type: `historical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** आघाटपुर, आटपुर और गंगोद्भेद तीर्थ; यह वैष्णव संप्रदाय का प्रमुख केंद्र था।

**Evidence:**

- [mor-401-450-posn-name.txt](../corpus/tourism_hindi/mor-401-450-posn-name.txt), physical lines 43-45.

## Q022: उनवास का दुर्गा मंदिर किस अन्य नाम से प्रसिद्ध है और उदयपुर से कितनी दूर है?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** पिप्पलादमाता के नाम से प्रसिद्ध; उदयपुर से 48 किलोमीटर दूर हल्दीघाटी के निकट है।

**Evidence:**

- [mor-451-500-posn-name.txt](../corpus/tourism_hindi/mor-451-500-posn-name.txt), physical lines 2-4.

## Q023: दस्तावेज़ के अनुसार वर्तमान केरल के गठन में जुलाई 1949 और नवंबर 1956 में क्या परिवर्तन हुए?

Type: `historical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** जुलाई 1949 में तिरुवितांकूर और कोच्चिन मिलकर तिरुकोच्चि बने; नवंबर 1956 में मलबार को तिरुकोच्चि में जोड़कर वर्तमान केरल बना।

**Evidence:**

- [mor-451-500-posn-name.txt](../corpus/tourism_hindi/mor-451-500-posn-name.txt), physical lines 38-42.

## Q024: केरल के महाप्रस्तर काल के श्मशान स्थलों के लिए कौन-कौन से नाम दिए गए हैं?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** कुडक्कल्लु, तोप्पिक्कल्लु, कल्मेशा, मुनियरा और नन्नंगाडि।

**Evidence:**

- [mor-501-550-posn-name.txt](../corpus/tourism_hindi/mor-501-550-posn-name.txt), physical lines 8-12.

## Q025: दस्तावेज़ में चिन्नार के आसपास कौन-से वन्यजीव और वर्षा की क्या विशेषता बताई गई है?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** दुर्लभ भूरे रंग की गिलहरियाँ; पास के चन्दनक्काडु में गौर और रास्ते में हाथी, चीतल, हनुमान-बंदर व मोर; औसतन वर्ष में 48 दिन वर्षा बताई गई है।

**Evidence:**

- [mor-501-550-posn-name.txt](../corpus/tourism_hindi/mor-501-550-posn-name.txt), physical lines 34-42.

## Q026: गावि में पर्यटक किन प्रकार के आवास में रह सकते हैं और कौन-सी गतिविधियाँ कर सकते हैं?

Type: `travel_planning` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** ग्रीन मैंशन इको लॉज, तंबू या पेड़ों पर बने घरों में रह सकते हैं; वन्यजीव निरीक्षण, ट्रेकिंग और गावि सरोवर में बोटिंग कर सकते हैं।

**Evidence:**

- [mor-551-600-posn-name.txt](../corpus/tourism_hindi/mor-551-600-posn-name.txt), physical lines 5-12.
- [mor-551-600-posn-name.txt](../corpus/tourism_hindi/mor-551-600-posn-name.txt), physical lines 17-18.

## Q027: माट्टुप्पेट्टि के इंडो-स्विस डेयरी फार्म में कितनी आधुनिक गोशालाएँ हैं और उनमें कितनी पर्यटकों के लिए खुली हैं?

Type: `numerical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** 11 आधुनिक गोशालाएँ हैं, जिनमें तीन पर्यटकों के लिए खुली बताई गई हैं।

**Evidence:**

- [mor-551-600-posn-name.txt](../corpus/tourism_hindi/mor-551-600-posn-name.txt), physical lines 37-40.

## Q028: नीलकुरिंजी कितने वर्षों में एक बार खिलता है और दस्तावेज़ में इसके कौन-से पिछले तथा अपेक्षित वर्ष दिए गए हैं?

Type: `temporal` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** बारह वर्ष में एक बार; दस्तावेज़ में पिछला खिलना 2006 और अपेक्षित अगला पूर्ण पुष्पोत्सव 2018 बताया गया है।

**Evidence:**

- [mor-601-650-posn-name.txt](../corpus/tourism_hindi/mor-601-650-posn-name.txt), physical lines 4-14.

## Q029: मुन्नार के चाय संग्रहालय में चाय उद्योग के इतिहास से जुड़ी कौन-सी वस्तुएँ प्रदर्शित हैं?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** खेती के विकास की कड़ियाँ, पुराने यंत्र, 1905 का टी रोलर, 1920 का पेल्टन व्हील, चाय ढोने वाली रेलगाड़ियों के कल-पुर्जे तथा चाय उत्पादन की प्रणालियाँ और चाय-पत्तियों के प्रकार।

**Evidence:**

- [mor-601-650-posn-name.txt](../corpus/tourism_hindi/mor-601-650-posn-name.txt), physical lines 15-20.

## Q030: तट्टेक्काडु पक्षी अभयारण्य किस पक्षी विशेषज्ञ के नाम से बनाया गया है और उसका क्षेत्रफल कितना बताया गया है?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** डॉ. सलीम अली के नाम से; पेरियार की दो धाराओं के बीच स्थित द्वीप का क्षेत्रफल 25 वर्ग किलोमीटर बताया गया है।

**Evidence:**

- [mor-651-700-posn-name.txt](../corpus/tourism_hindi/mor-651-700-posn-name.txt), physical lines 1-7.

## Q031: पेरियार में नौका-विहार के दौरान किस प्रकार का वन्यजीव दृश्य दिखाई देता है?

Type: `factoid` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** नदी के तट पर घने घास के मैदानों में चरते हाथियों के झुंड दिखाई देते हैं।

**Evidence:**

- [mor-651-700-posn-name.txt](../corpus/tourism_hindi/mor-651-700-posn-name.txt), physical lines 30-34.

## Q032: वागमण के पास किन तीन धर्मों से संबंधित स्थल बताए गए हैं?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** मुस्लिम तंगल का मकबरा, हिंदू मुरुकन का मंदिर और क्रूस पहाड़ नाम से पहचाना जाने वाला ईसाई गिरजाघर।

**Evidence:**

- [mor-701-750-posn-name.txt](../corpus/tourism_hindi/mor-701-750-posn-name.txt), physical lines 8-10.

## Q033: वट्टावडा में पहाड़ी ढलानों का खेती के लिए कैसे उपयोग होता है और यह मुन्नार से कितनी दूर है?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** पहाड़ी चढ़ाइयों को समतल बनाकर साग-सब्जियाँ उगाई जाती हैं; यह मुन्नार से 45 किलोमीटर दूर है।

**Evidence:**

- [mor-701-750-posn-name.txt](../corpus/tourism_hindi/mor-701-750-posn-name.txt), physical lines 15-20.
- [mor-701-750-posn-name.txt](../corpus/tourism_hindi/mor-701-750-posn-name.txt), physical lines 25-25.

## Q034: मलयाल कलाग्रामम् में किन कलाओं और अन्य विषयों का प्रशिक्षण मिलता है?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** चित्र रचना, शिल्पकला, संगीत, नृत्य, मिट्टी के बर्तन बनाने की कला तथा योग और संस्कृत का प्रशिक्षण मिलता है।

**Evidence:**

- [mor-751-800-posn-name.txt](../corpus/tourism_hindi/mor-751-800-posn-name.txt), physical lines 5-9.

## Q035: मुष़प्पिलंगाडु बीच पर वाहन से घूमने का क्या आकर्षण है और चट्टानें तैराकों के लिए कैसे सहायक बताई गई हैं?

Type: `explanation` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** लगभग चार किलोमीटर लंबे ड्राइव-इन समुद्रतट पर वाहन से यात्रा की जा सकती है; चट्टानें तेज लहरें रोककर प्राकृतिक कुंड बनाती हैं।

**Evidence:**

- [mor-751-800-posn-name.txt](../corpus/tourism_hindi/mor-751-800-posn-name.txt), physical lines 17-21.

## Q036: तलश्शेरी की लोगन स्ट्रीट किन वस्तुओं और भोजन के लिए प्रसिद्ध है?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** मिठाइयों, सेवइयों, कपड़ों और बिरियानी के लिए; वहाँ का पैरिस होटल बिरियानी के लिए प्रसिद्ध है।

**Evidence:**

- [mor-801-850-posn-name.txt](../corpus/tourism_hindi/mor-801-850-posn-name.txt), physical lines 11-13.

## Q037: श्रीमुत्तप्पन मंदिर में प्रवेश संबंधी क्या विशेषता है और वहाँ कौन-सा लोकनृत्य देखा जा सकता है?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** किसी भी जाति या धर्म का भक्त प्रवेश कर सकता है; तेय्यम लोकनृत्य देखा जा सकता है।

**Evidence:**

- [mor-801-850-posn-name.txt](../corpus/tourism_hindi/mor-801-850-posn-name.txt), physical lines 26-32.

## Q038: बेक्कल की भीड़भाड़ के बाद शांत वातावरण के लिए किस समुद्रतट का सुझाव है और वह कितनी दूर है?

Type: `travel_planning` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** काप्पिल समुद्रतट; यह बेक्कल से छह किलोमीटर दूर है।

**Evidence:**

- [mor-851-900-posn-name.txt](../corpus/tourism_hindi/mor-851-900-posn-name.txt), physical lines 29-32.

## Q039: पडन्ना में गुल मुहम्मद ने सीपी की खेती को पर्यटन से किस तरह जोड़ा?

Type: `explanation` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** उन्होंने सीपी की खेती को पर्यटन का हिस्सा बनाया और ओय्स्टर ओपरा अभियान चलाया, जिससे ग्रामीण पारंपरिक आजीविका बनाए रखते हुए पर्यटन का लाभ ले सके।

**Evidence:**

- [mor-851-900-posn-name.txt](../corpus/tourism_hindi/mor-851-900-posn-name.txt), physical lines 35-44.

## Q040: आंचुतेन्गु नाम का कारण क्या बताया गया है और वहाँ ईस्ट इंडिया कंपनी ने अपना पहला केरल व्यापार केंद्र कब बनाया?

Type: `historical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** उस भूभाग में नारियल के पाँच पेड़ होने से नाम आंचुतेन्गु पड़ा; व्यापार केंद्र 1684 में स्थापित किया गया।

**Evidence:**

- [mor-901-950-posn-name.txt](../corpus/tourism_hindi/mor-901-950-posn-name.txt), physical lines 10-17.

## Q041: उत्तरम कयम पहुँचने के लिए नेय्यार रिज़र्वायर से आगे का मार्ग क्या है?

Type: `travel_planning` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** नेय्यार रिज़र्वायर से नाव लेकर कोम्बा पहुँचना होता है और वहाँ से दो किलोमीटर घने जंगल में पैदल चलकर उत्तरम कयम पहुँचा जा सकता है।

**Evidence:**

- [mor-901-950-posn-name.txt](../corpus/tourism_hindi/mor-901-950-posn-name.txt), physical lines 39-44.

## Q042: कल्लार में वन भ्रमण के लिए गाइड की व्यवस्था किसने की है और वन संरक्षण समिति में कौन शामिल हैं?

Type: `explanation` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** कल्लार वन संरक्षण समिति गाइड नियुक्त करती है; समिति स्थानीय निवासियों और वन विभाग ने मिलकर बनाई है।

**Evidence:**

- [mor-951-1000-posn-name.txt](../corpus/tourism_hindi/mor-951-1000-posn-name.txt), physical lines 7-14.

## Q043: राजा रवि वर्मा का जन्म कहाँ हुआ और उनके प्रथम गुरु कौन थे?

Type: `historical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** किलिमानूर राजमहल में जन्म हुआ; उनके प्रथम गुरु उनके मामा राज वर्मा थे।

**Evidence:**

- [mor-951-1000-posn-name.txt](../corpus/tourism_hindi/mor-951-1000-posn-name.txt), physical lines 37-40.

## Q044: शिमला की माल रोड पर पर्यटक पैदल घूमते हुए खरीदारी क्यों करते हैं?

Type: `explanation` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** माल रोड पर वाहन नहीं चलते, इसलिए पर्यटक पैदल घूमते हुए खरीदारी करते हैं।

**Evidence:**

- [mor-1001-1050-posn-name.txt](../corpus/tourism_hindi/mor-1001-1050-posn-name.txt), physical lines 15-17.

## Q045: कुफरी के चिड़ियाघर में कौन-कौन से जानवर बताए गए हैं?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** तिब्बती भेड़िया, ब्राउन बियर, बार्किंग डियर, याक, काला भालू और तेंदुआ।

**Evidence:**

- [mor-1001-1050-posn-name.txt](../corpus/tourism_hindi/mor-1001-1050-posn-name.txt), physical lines 40-45.

## Q046: डलहौजी की ठंडी सड़क और गर्म सड़क में क्या अंतर है और वे किन दो चौकों को जोड़ती हैं?

Type: `comparison` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** दोनों गांधी चौक और सुभाष चौक को जोड़ती हैं; गर्म सड़क धूप वाली और ठंडी सड़क छायादार है।

**Evidence:**

- [mor-1051-1100-posn-name.txt](../corpus/tourism_hindi/mor-1051-1100-posn-name.txt), physical lines 15-18.

## Q047: खजियार को किस उपनाम से पुकारा गया है और वहाँ पर्यटकों के लिए कौन-से आकर्षण बताए गए हैं?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** हिमालय का स्विट्जरलैंड; देवदार के जंगल से घिरा मखमली मैदान, तंबू में रहने का अवसर और घुड़सवारी प्रमुख आकर्षण हैं।

**Evidence:**

- [mor-1051-1100-posn-name.txt](../corpus/tourism_hindi/mor-1051-1100-posn-name.txt), physical lines 42-50.

## Q048: चंबा के प्रमुख दर्शनीय स्थल और दो प्रसिद्ध सांस्कृतिक या धार्मिक आयोजन कौन-से हैं?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** लक्ष्मीनारायण मंदिर समूह, रंगमहल, भूरिसिंह म्यूजियम और चौगान; मिंजर मेला और मणिमहेश यात्रा।

**Evidence:**

- [mor-1101-1150-posn-name.txt](../corpus/tourism_hindi/mor-1101-1150-posn-name.txt), physical lines 6-11.

## Q049: कुल्लू को कौन-सी नदी दो भागों में बाँटती है और उन भागों के क्या नाम हैं?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** सरवरी नदी; ऊपरी भाग ढालपुर और दूसरा अखाड़ा बाजार कहलाता है।

**Evidence:**

- [mor-1101-1150-posn-name.txt](../corpus/tourism_hindi/mor-1101-1150-posn-name.txt), physical lines 45-50.

## Q050: नगर में किस प्रसिद्ध चित्रकार की रचनाएँ संग्रहित हैं और कुल्लू के इतिहास में नगर का क्या स्थान रहा है?

Type: `historical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** निकोलस रोरिख की रचनाएँ आर्ट गैलरी में हैं; कुल्लू से 26 किलोमीटर दूर नगर प्राचीन काल में कुल्लू की राजधानी था।

**Evidence:**

- [mor-1151-1200-posn-name.txt](../corpus/tourism_hindi/mor-1151-1200-posn-name.txt), physical lines 14-19.

## Q051: रोहतांग जाने वाले यात्रियों को सुबह जल्दी पहुँचने की सलाह किस कारण दी गई है?

Type: `explanation` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** गर्मियों में तंग और खतरनाक रास्तों पर बहुत यातायात होता है; जल्दी पहुँचने पर समय से लौटने में कम कठिनाई होती है।

**Evidence:**

- [mor-1151-1200-posn-name.txt](../corpus/tourism_hindi/mor-1151-1200-posn-name.txt), physical lines 38-41.

## Q052: किन्नौर जाने के लिए कौन-से मौसम अनुकूल बताए गए हैं और बरसात में क्या समस्या आती है?

Type: `travel_planning` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** मई-जून अनुकूल हैं और कुछ लोग सितंबर से मध्य अक्टूबर तक जाते हैं; बरसात में शिमला, किन्नौर और स्पिति के बीच रास्ते बुरी तरह टूट जाते हैं।

**Evidence:**

- [mor-1201-1250-posn-name.txt](../corpus/tourism_hindi/mor-1201-1250-posn-name.txt), physical lines 34-36.

## Q053: चन्द्र और भागा नदियाँ कहाँ मिलती हैं तथा संगम के बाद नदी किन नामों से जानी जाती है?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** तांडी संगम पर मिलकर चन्द्रभागा बनती हैं और आगे चलकर चिनाब कहलाती है।

**Evidence:**

- [mor-1201-1250-posn-name.txt](../corpus/tourism_hindi/mor-1201-1250-posn-name.txt), physical lines 43-47.

## Q054: मुख्य मार्ग से चन्द्रताल तक पहुँचने के लिए कितना रास्ता वाहन से और कितना पैदल तय करना बताया गया है?

Type: `numerical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** 11 किलोमीटर वाहन से और तीन किलोमीटर पैदल।

**Evidence:**

- [mor-1251-1300-posn-name.txt](../corpus/tourism_hindi/mor-1251-1300-posn-name.txt), physical lines 7-10.

## Q055: ताबो को किस नाम से पुकारा गया है और वहाँ कौन-कौन सी कलात्मक चीजें देखने योग्य हैं?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** हिमालय की अजंता; साधक-साधिकाओं की मिट्टी की मूर्तियाँ, बौद्ध विहार, ध्यान कक्ष, संग्रहालय और पेंटिंग देखने योग्य हैं।

**Evidence:**

- [mor-1251-1300-posn-name.txt](../corpus/tourism_hindi/mor-1251-1300-posn-name.txt), physical lines 22-28.

## Q056: दस्तावेज़ में पटनीटाप और सानासर को किन साहसिक खेलों से जोड़ा गया है?

Type: `comparison` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** पटनीटाप में सर्दियों में स्कीइंग और सीखने की व्यवस्था बताई गई है; सानासर घाटी खास तौर पर पैराग्लाइडिंग के लिए विकसित की गई है।

**Evidence:**

- [mor-1301-1350-posn-name.txt](../corpus/tourism_hindi/mor-1301-1350-posn-name.txt), physical lines 14-23.

## Q057: डल झील के शिकारे और हाउस बोट्स पर्यटकों को किस प्रकार के अलग अनुभव देते हैं?

Type: `comparison` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** शिकारे झील और टापुओं की सैर कराते हैं; हाउस बोट्स पानी पर तैरते घरों जैसा अनुभव देती हैं और रात की रोशनी दृश्य को मनमोहक बनाती है।

**Evidence:**

- [mor-1301-1350-posn-name.txt](../corpus/tourism_hindi/mor-1301-1350-posn-name.txt), physical lines 44-50.

## Q058: निशात बाग, शालीमार बाग और चश्मेशाही के निर्माण का श्रेय किन्हें दिया गया है?

Type: `historical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** निशात बाग आसिफ खान ने; शालीमार बाग जहाँगीर ने नूरजहाँ के लिए 1616 में; चश्मेशाही शाहजहाँ ने 1632 में बनवाया था।

**Evidence:**

- [mor-1351-1400-posn-name.txt](../corpus/tourism_hindi/mor-1351-1400-posn-name.txt), physical lines 6-11.

## Q059: गुलमर्ग में गर्मियों और सर्दियों के पर्यटन आकर्षण कैसे अलग बताए गए हैं?

Type: `comparison` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** गर्मियों में हरे घास के ढलान और गोल्फ मैदान आकर्षित करते हैं; सर्दियों में स्की रिसोर्ट और बर्फ के खेल प्रमुख हैं।

**Evidence:**

- [mor-1351-1400-posn-name.txt](../corpus/tourism_hindi/mor-1351-1400-posn-name.txt), physical lines 13-21.

## Q060: लद्दाख के मुखौटा नृत्य में कौन भाग लेते हैं और उनका अभ्यास कैसे होता है?

Type: `explanation` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** केवल लामा लोग भाग लेते हैं; वे विचित्र पशुओं के वेश और मुखौटे पहनकर बचपन से इसका अभ्यास करते हैं।

**Evidence:**

- [mor-1401-1450-posn-name.txt](../corpus/tourism_hindi/mor-1401-1450-posn-name.txt), physical lines 2-6.

## Q061: चंडीगढ़ के रॉक गार्डन को किसने बनाया और उसमें किस प्रकार की सामग्री का उपयोग किया गया?

Type: `historical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** नेकचंद ने बनाया; टूटी-फूटी घरेलू वस्तुओं और कचरे में पड़ी वस्तुओं का उपयोग किया।

**Evidence:**

- [mor-1401-1450-posn-name.txt](../corpus/tourism_hindi/mor-1401-1450-posn-name.txt), physical lines 32-34.

## Q062: स्वर्ण मंदिर के नाम का कारण क्या बताया गया है और किस शासक ने संगमरमर तथा ताँबे से इसे मढ़वाया था?

Type: `historical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** मंदिर पर सोने की परत चढ़ने से स्वर्ण मंदिर नाम पड़ा; महाराजा रणजीत सिंह ने 1803 में आधा भाग संगमरमर और आधा ताँबे से मढ़वाया था।

**Evidence:**

- [mor-1451-1500-posn-name.txt](../corpus/tourism_hindi/mor-1451-1500-posn-name.txt), physical lines 7-11.

## Q063: अमृतसर के भोजन और स्वर्ण मंदिर के पास के बाजार की कौन-सी विशेष वस्तुएँ बताई गई हैं?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** छोले-भटूरे, अमृतसरी मछली और लस्सी; बाजार में अचार, मुरब्बा, आमपापड़ और बड़ियाँ मिलती हैं।

**Evidence:**

- [mor-1451-1500-posn-name.txt](../corpus/tourism_hindi/mor-1451-1500-posn-name.txt), physical lines 35-39.

## Q064: दस्तावेज़ के अनुसार ताजमहल कब बनकर तैयार हुआ और उसके निर्माण में कितना समय लगा?

Type: `numerical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** 1653 में तैयार हुआ और लगभग 22 वर्ष लगे।

**Evidence:**

- [mor-1501-1550-posn-name.txt](../corpus/tourism_hindi/mor-1501-1550-posn-name.txt), physical lines 5-8.

## Q065: एतमादुद्दौला का मकबरा किसने और किसकी याद में बनवाया था?

Type: `historical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** बेगम नूरजहाँ ने अपने पिता ग्यासुद्दीन बेग की याद में बनवाया था।

**Evidence:**

- [mor-1501-1550-posn-name.txt](../corpus/tourism_hindi/mor-1501-1550-posn-name.txt), physical lines 40-44.

## Q066: फतेहपुर सीकरी के दीवान-ए-खास और दीवान-ए-आम का उपयोग कैसे अलग था?

Type: `comparison` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** दीवान-ए-खास में अकबर नवरत्नों से मंत्रणा करता था; दीवान-ए-आम में जनता की समस्याएँ और शिकायतें सुनकर न्याय करता था।

**Evidence:**

- [mor-1551-1600-posn-name.txt](../corpus/tourism_hindi/mor-1551-1600-posn-name.txt), physical lines 6-9.

## Q067: लखनऊ के बड़े इमामबाड़े का निर्माण किसने, कब और किस उद्देश्य से करवाया था?

Type: `historical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** नवाब आसिफुद्दौला ने 1784 में अकाल से जनता को राहत देने के लिए करवाया था।

**Evidence:**

- [mor-1551-1600-posn-name.txt](../corpus/tourism_hindi/mor-1551-1600-posn-name.txt), physical lines 38-43.

## Q068: रूमी दरवाजे का दूसरा नाम क्या है और उसके निर्माण में किन दो सामग्रियों का उपयोग नहीं हुआ बताया गया है?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** तुर्किश गेटवे; लकड़ी और लोहे का उपयोग नहीं हुआ बताया गया है।

**Evidence:**

- [mor-1601-1650-posn-name.txt](../corpus/tourism_hindi/mor-1601-1650-posn-name.txt), physical lines 1-3.

## Q069: इलाहाबाद संग्रहालय में किन प्रकार की कलात्मक और ऐतिहासिक वस्तुओं का संग्रह बताया गया है?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** कच्ची मिट्टी की मूर्तियाँ, शिल्प के नमूने, निकोलस रोरिच की पेंटिंग्स, राजस्थानी लघुचित्र और कौशांबी की खुदाई से मिली ऐतिहासिक वस्तुएँ।

**Evidence:**

- [mor-1601-1650-posn-name.txt](../corpus/tourism_hindi/mor-1601-1650-posn-name.txt), physical lines 42-46.

## Q070: वाराणसी नाम किन दो नदियों से जुड़ा बताया गया है और इसे घाटों का शहर क्यों कहते हैं?

Type: `explanation` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** वरुना और असि नदियों से; गंगा के पश्चिमी किनारे बसे शहर में बहुत-से घाट हैं।

**Evidence:**

- [mor-1651-1700-posn-name.txt](../corpus/tourism_hindi/mor-1651-1700-posn-name.txt), physical lines 2-4.

## Q071: झाँसी के रानी महल का पुराना नाम क्या था और वहाँ के संग्रहालय में मूर्तियाँ कहाँ से लाई गई हैं?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** बाई साहब की हवेली; बुंदेलखंड के चांदपुर और दुहाई स्थलों से मूर्तियाँ लाई गई हैं।

**Evidence:**

- [mor-1651-1700-posn-name.txt](../corpus/tourism_hindi/mor-1651-1700-posn-name.txt), physical lines 43-49.

## Q072: पटना के कौन-कौन से पुराने नाम दस्तावेज़ में दिए गए हैं?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** कुसुमपुर, पुष्पापुर, पाटलिपुत्र और अजीमाबाद।

**Evidence:**

- [mor-1701-1750-posn-name.txt](../corpus/tourism_hindi/mor-1701-1750-posn-name.txt), physical lines 1-3.

## Q073: खुदाबख्श ओरिएंटल लाइब्रेरी में किन भाषाओं की हस्तलिखित पुस्तकें और किस प्रकार के चित्र हैं?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** अरबी और फारसी की हस्तलिखित पुस्तकें तथा राजपूत और मुगलों की पेंटिंग्स हैं।

**Evidence:**

- [mor-1701-1750-posn-name.txt](../corpus/tourism_hindi/mor-1701-1750-posn-name.txt), physical lines 18-19.

## Q074: नालंदा विश्वविद्यालय किस शासक ने किस सदी में बनवाया था और उसकी जलनिकासी की क्या विशेषता बताई गई है?

Type: `historical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** कुमारगुप्त प्रथम ने पाँचवीं सदी में; जलनिकासी इतनी अच्छी थी कि खंडहरों में भी वर्षा का पानी जमा नहीं होता बताया गया है।

**Evidence:**

- [mor-1751-1800-posn-name.txt](../corpus/tourism_hindi/mor-1751-1800-posn-name.txt), physical lines 6-11.

## Q075: बरैला झील और कावर झील के निकटतम रेलवे स्टेशन कौन-से बताए गए हैं?

Type: `comparison` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** बरैला झील का हाजीपुर और कावर झील का बरौनी।

**Evidence:**

- [mor-1751-1800-posn-name.txt](../corpus/tourism_hindi/mor-1751-1800-posn-name.txt), physical lines 17-24.
- [mor-1751-1800-posn-name.txt](../corpus/tourism_hindi/mor-1751-1800-posn-name.txt), physical lines 25-29.

## Q076: पंचघाघ की विशेषता क्या है और यह रांची तथा खूंटी से कितनी दूर बताया गया है?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** पाँच जलप्रपात एक साथ कतार में गिरते हैं; रांची से 40 और खूंटी से पाँच किलोमीटर दूर है।

**Evidence:**

- [mor-1801-1850-posn-name.txt](../corpus/tourism_hindi/mor-1801-1850-posn-name.txt), physical lines 10-12.

## Q077: कौसानी की यात्रा में जुलाई-अगस्त से बचने का क्या कारण बताया गया है और अक्टूबर-नवंबर क्यों उपयुक्त हैं?

Type: `travel_planning` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** बरसात में भूस्खलन या अन्य कारणों से मार्ग बाधित हो सकते हैं; अक्टूबर-नवंबर में मौसम सुहावना और हिमालय की चोटियाँ साफ दिखाई देती हैं।

**Evidence:**

- [mor-1801-1850-posn-name.txt](../corpus/tourism_hindi/mor-1801-1850-posn-name.txt), physical lines 33-39.

## Q078: पिंडारी ग्लेशियर के लिए आयोजित टूर में कौन-कौन से खर्च शामिल बताए गए हैं?

Type: `travel_planning` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** रास्ते में ठहरना, भोजन, गाइड और पोर्टर का खर्च शामिल है; टूर कुमाऊँ मंडल विकास निगम आयोजित करता है।

**Evidence:**

- [mor-1851-1900-posn-name.txt](../corpus/tourism_hindi/mor-1851-1900-posn-name.txt), physical lines 12-16.

## Q079: आमेर के डोली महल का नाम उसकी किस आकृति से जुड़ा है?

Type: `explanation` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** इसकी आकृति उस डोली या पालकी जैसी है जिसमें प्राचीन काल में राजपूत महिलाएँ आती-जाती थीं।

**Evidence:**

- [mor-1851-1900-posn-name.txt](../corpus/tourism_hindi/mor-1851-1900-posn-name.txt), physical lines 44-47.

## Q080: अमरकंटक से निकलने वाली कौन-सी तीन नदियाँ दस्तावेज़ में बताई गई हैं?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** नर्मदा, सोन और जोहिला।

**Evidence:**

- [mor-1901-1950-posn-name.txt](../corpus/tourism_hindi/mor-1901-1950-posn-name.txt), physical lines 8-11.
- [mor-1901-1950-posn-name.txt](../corpus/tourism_hindi/mor-1901-1950-posn-name.txt), physical lines 32-33.

## Q081: गंगाजी का शीतकालीन निवास किस गाँव में बताया गया है और अक्षय तृतीया से पहले डोली कब निकलती है?

Type: `temporal` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** मुखीमठ या मुखबा में; अक्षय तृतीया से एक दिन पहले डोली मुखबा से गंगोत्री के लिए प्रस्थान करती है।

**Evidence:**

- [mor-1901-1950-posn-name.txt](../corpus/tourism_hindi/mor-1901-1950-posn-name.txt), physical lines 40-46.

## Q082: हर की दून की यात्रा में बेस कैंप कहाँ है, आगे कितना ट्रेक है और प्रवेश के लिए किसकी अनुमति चाहिए?

Type: `travel_planning` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** सांखरी बेस कैंप है; आगे लगभग 35 किलोमीटर का ट्रेक है; गोविंद पशु विहार क्षेत्र में प्रवेश के लिए वन विभाग की अनुमति चाहिए।

**Evidence:**

- [mor-1951-2000-posn-name.txt](../corpus/tourism_hindi/mor-1951-2000-posn-name.txt), physical lines 21-30.

## Q083: दस्तावेज़ में कुतुब मीनार की ऊँचाई और मंजिलों की संख्या क्या दी गई है?

Type: `numerical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** ऊँचाई 72.6 मीटर और पाँच मंजिलें।

**Evidence:**

- [mor-1951-2000-posn-name.txt](../corpus/tourism_hindi/mor-1951-2000-posn-name.txt), physical lines 45-48.

## Q084: मुन्नार नाम का अर्थ क्या बताया गया है और शहर में किन तीन नदियों का संगम होता है?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** तमिल में तीन नदियाँ; मुदिरापुझा, नल्लाथानी और कुन्दला का संगम होता है।

**Evidence:**

- [mor-2001-2050-posn-name.txt](../corpus/tourism_hindi/mor-2001-2050-posn-name.txt), physical lines 4-7.

## Q085: एराविकुलम राष्ट्रीय उद्यान मुन्नार से कितनी दूर है और पर्यटकों के प्रवेश की क्या सीमा बताई गई है?

Type: `travel_planning` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** मुन्नार से 15 किलोमीटर दूर; 97 वर्ग किलोमीटर के उद्यान में पर्यटकों को राजमला क्षेत्र के केवल कुछ हिस्से में घूमने की अनुमति है।

**Evidence:**

- [mor-2001-2050-posn-name.txt](../corpus/tourism_hindi/mor-2001-2050-posn-name.txt), physical lines 34-36.

## Q086: पुरी को पुरुषोत्तम क्षेत्र और शंखक्षेत्र कहने के क्या कारण बताए गए हैं?

Type: `explanation` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** नारायण के जगन्नाथ रूप में वास करने से पुरुषोत्तम क्षेत्र; शंख जैसी आकृति होने से शंखक्षेत्र कहा गया है।

**Evidence:**

- [mor-2051-2100-posn-name.txt](../corpus/tourism_hindi/mor-2051-2100-posn-name.txt), physical lines 6-12.

## Q087: जगन्नाथ, सुभद्रा और बलभद्र की प्रतिमाएँ किस सामग्री की बनी हैं और कहाँ विराजमान बताई गई हैं?

Type: `factoid` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** काष्ठ की प्रतिमाएँ हैं और पत्थर के सिंहासन पर विराजमान बताई गई हैं।

**Evidence:**

- [mor-2051-2100-posn-name.txt](../corpus/tourism_hindi/mor-2051-2100-posn-name.txt), physical lines 34-35.

## Q088: पुरी से कौन-से हस्तशिल्प और किस नाम की साड़ियाँ खरीदी जा सकती हैं?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** पत्थर की मूर्तियाँ, एप्लीक वर्क के बंदनवार, छाते व लैम्पशेड, पटचित्र, शंख-सीपी की वस्तुएँ; कोटकी, विचित्रपुरी और सम्बलपुरी साड़ियाँ।

**Evidence:**

- [mor-2101-2150-posn-name.txt](../corpus/tourism_hindi/mor-2101-2150-posn-name.txt), physical lines 1-4.

## Q089: ओरछा के जहाँगीर महल का निर्माण किसने और किस घटना की स्मृति में कराया था?

Type: `historical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** राजा वीर सिंह जू देव ने सत्रहवीं सदी में जहाँगीर की ओरछा यात्रा की स्मृति में कराया था।

**Evidence:**

- [mor-2101-2150-posn-name.txt](../corpus/tourism_hindi/mor-2101-2150-posn-name.txt), physical lines 26-29.

## Q090: ओरछा की राजछतरियाँ कहाँ स्थित हैं और उनकी संख्या कितनी बताई गई है?

Type: `numerical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** बेतवा नदी के किनारे कंचन घाट पर 14 भव्य छतरियाँ हैं।

**Evidence:**

- [mor-2151-2200-posn-name.txt](../corpus/tourism_hindi/mor-2151-2200-posn-name.txt), physical lines 20-20.

## Q091: बाबर ने ग्वालियर दुर्ग को किस उपमा से पुकारा था?

Type: `factoid` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** भारत के दुर्गों का मोती।

**Evidence:**

- [mor-2151-2200-posn-name.txt](../corpus/tourism_hindi/mor-2151-2200-posn-name.txt), physical lines 45-50.

## Q092: जयविलास महल के संग्रहालय की चाँदी की रेलगाड़ी का क्या उपयोग था?

Type: `factoid` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** मेज पर बनी पटरियों पर घूमकर मेहमानों को भोजन और पेय परोसने के लिए उपयोग होती थी।

**Evidence:**

- [mor-2201-2250-posn-name.txt](../corpus/tourism_hindi/mor-2201-2250-posn-name.txt), physical lines 13-22.

## Q093: तानसेन की स्मृति में ग्वालियर में कौन-सा आयोजन होता है और दस्तावेज़ में उसका समय क्या दिया गया है?

Type: `temporal` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** तानसेन समाधि पर राष्ट्रीय संगीत समारोह; प्रत्येक वर्ष नवंबर-दिसंबर में।

**Evidence:**

- [mor-2201-2250-posn-name.txt](../corpus/tourism_hindi/mor-2201-2250-posn-name.txt), physical lines 26-30.

## Q094: समुद्र मंथन की कथा के अनुसार अमृत की बूँदें किन चार स्थानों पर गिरी थीं?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** प्रयाग, नासिक, उज्जैन और हरिद्वार।

**Evidence:**

- [mor-2251-2300-posn-name.txt](../corpus/tourism_hindi/mor-2251-2300-posn-name.txt), physical lines 7-12.

## Q095: कुंभ के बारह-वर्षीय चक्र के बारे में दस्तावेज़ में विद्वानों के कौन-से भिन्न मत बताए गए हैं?

Type: `comparison` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** कुछ विद्वान बारहवें वर्ष कुंभ निश्चित मानते हैं; दूसरे मत में ज्योतिषीय योग आवश्यक है और योग के अनुसार ग्यारहवें या तेरहवें वर्ष भी कुंभ हो सकता है।

**Evidence:**

- [mor-2251-2300-posn-name.txt](../corpus/tourism_hindi/mor-2251-2300-posn-name.txt), physical lines 24-35.

## Q096: वर्तमान बोधिवृक्ष को बुद्ध के समय के वृक्ष की कौन-सी पीढ़ी बताया गया है और बोधगया किस नदी के तट पर है?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** पाँचवीं पीढ़ी; निरंजना या फाल्गू नदी के तट पर।

**Evidence:**

- [mor-2301-2350-posn-name.txt](../corpus/tourism_hindi/mor-2301-2350-posn-name.txt), physical lines 24-26.

## Q097: पावापुरी का जैन धर्म में क्या महत्व है और पटना से उसकी दूरी कितनी बताई गई है?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** चौबीसवें तीर्थंकर भगवान महावीर की निर्वाणस्थली; पटना से 90 किलोमीटर दूर।

**Evidence:**

- [mor-2301-2350-posn-name.txt](../corpus/tourism_hindi/mor-2301-2350-posn-name.txt), physical lines 48-51.

## Q098: श्रावणी मेले में काँवड़िए गंगाजल कहाँ से लाते हैं और बैद्यनाथ धाम तक लगभग कितनी पैदल यात्रा करते हैं?

Type: `travel_planning` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** सुल्तानगंज से गंगाजल लाकर लगभग सौ किलोमीटर की पैदल यात्रा करते हैं।

**Evidence:**

- [mor-2351-2400-posn-name.txt](../corpus/tourism_hindi/mor-2351-2400-posn-name.txt), physical lines 9-18.

## Q099: नौलखा मंदिर का नाम किस खर्च से जुड़ा है, उसमें किनकी मूर्तियाँ हैं और खर्च किसने वहन किया?

Type: `historical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** निर्माण में नौ लाख रुपये खर्च हुए; राधा-कृष्ण की युगल मूर्तियाँ हैं; चारुशीला देवी ने खर्च वहन किया।

**Evidence:**

- [mor-2351-2400-posn-name.txt](../corpus/tourism_hindi/mor-2351-2400-posn-name.txt), physical lines 37-40.

## Q100: मलूटी के शिव मंदिर और देवी मौलिशा का मंदिर किन अलग निर्माण शैलियों में बने हैं?

Type: `comparison` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** शिव मंदिर शिखारा शैली में और देवी मौलिशा का मंदिर बंगाली निर्माण शैली में बना है।

**Evidence:**

- [mor-2401-2450-posn-name.txt](../corpus/tourism_hindi/mor-2401-2450-posn-name.txt), physical lines 9-15.

## Q101: दस्तावेज़ के अनुसार मलूटी में पहले कितने मंदिर थे, अब कितने हैं और उनमें शिव मंदिर कितने हैं?

Type: `numerical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** पहले 108, दस्तावेज़ में वर्णित समय पर 72, जिनमें 58 शिव मंदिर हैं।

**Evidence:**

- [mor-2401-2450-posn-name.txt](../corpus/tourism_hindi/mor-2401-2450-posn-name.txt), physical lines 22-24.

## Q102: कोनार डैम किस नदी पर है, कब तैयार हुआ और उसकी लंबाई तथा ऊँचाई क्या बताई गई है?

Type: `numerical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** कोनार नदी पर; 1955 में तैयार; लंबाई 885 मीटर और ऊँचाई 48 मीटर।

**Evidence:**

- [mor-2451-2500-posn-name.txt](../corpus/tourism_hindi/mor-2451-2500-posn-name.txt), physical lines 14-20.

## Q103: इसको गाँव की चट्टानों और गुफाओं का पुरातात्विक महत्व क्या बताया गया है?

Type: `explanation` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** चट्टानों पर पेंटिंग्स हैं जिन्हें पुरातत्ववेत्ता मध्यकालीन बताते हैं; गहरी गुफाओं में हिमयुगीन मानव निवास के प्रमाण का दावा भी दिया गया है।

**Evidence:**

- [mor-2451-2500-posn-name.txt](../corpus/tourism_hindi/mor-2451-2500-posn-name.txt), physical lines 29-37.

## Q104: रजरप्पा का छिन्नमस्तिका मंदिर किन नदियों के संगम पर है और वहाँ का प्रपात कितना ऊँचा बताया गया है?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** दामोदर और भेरा या भैरवी नदियों के संगम पर; भैरवी के दामोदर में गिरने से 23 फीट ऊँचा प्रपात बनता है।

**Evidence:**

- [mor-2501-2550-posn-name.txt](../corpus/tourism_hindi/mor-2501-2550-posn-name.txt), physical lines 3-9.

## Q105: सम्मेद शिखरजी का जैन धर्म में क्या महत्व है और किन दो संप्रदायों के लोग इसे पूजते हैं?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** 24 में से 20 तीर्थंकरों की निर्वाणभूमि; दिगंबर और श्वेतांबर दोनों इसे पूजते हैं।

**Evidence:**

- [mor-2501-2550-posn-name.txt](../corpus/tourism_hindi/mor-2501-2550-posn-name.txt), physical lines 33-35.

## Q106: साहेबगंज में प्रस्तावित फॉसिल पार्क का उद्देश्य क्या बताया गया है?

Type: `explanation` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** पौधों के जीवाश्मों को एक जगह सुरक्षित करके उनकी प्राकृतिक अवस्था में संग्रहालय में संकलित करना।

**Evidence:**

- [mor-2551-2600-posn-name.txt](../corpus/tourism_hindi/mor-2551-2600-posn-name.txt), physical lines 5-8.

## Q107: राजमहल को बंगाल की राजधानी बनाने के लिए उसकी स्थिति को उपयुक्त क्यों माना गया था?

Type: `explanation` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** एक ओर दुर्गम राजमहल पहाड़ी और दूसरी ओर गंगा होने के कारण सुरक्षा की दृष्टि से; राजा मान सिंह ने राजधानी गौर से राजमहल स्थानांतरित की।

**Evidence:**

- [mor-2551-2600-posn-name.txt](../corpus/tourism_hindi/mor-2551-2600-posn-name.txt), physical lines 20-22.

## Q108: बोकारो इस्पात कारखाने की स्थापना और उत्पादन शुरू होने के वर्ष कौन-से बताए गए हैं?

Type: `historical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** स्थापना 1964 में और उत्पादन 1974 से शुरू हुआ।

**Evidence:**

- [mor-2601-2650-posn-name.txt](../corpus/tourism_hindi/mor-2601-2650-posn-name.txt), physical lines 10-13.

## Q109: भद्रकाली मंदिर परिसर के सहस्रलिंगी शिवलिंग की विशेषता क्या है?

Type: `numerical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** उसमें 1008 छोटे-छोटे शिवलिंग उकेरे गए हैं।

**Evidence:**

- [mor-2601-2650-posn-name.txt](../corpus/tourism_hindi/mor-2601-2650-posn-name.txt), physical lines 21-29.

## Q110: मोर्टिलो टावर का निर्माण किस अधिकारी ने कब कराया और उसमें कितनी खिड़कियाँ बताई गई हैं?

Type: `historical` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** सर मार्टिन ने 1856 में; 56 खिड़कियाँ हैं।

**Evidence:**

- [mor-2651-2700-posn-name.txt](../corpus/tourism_hindi/mor-2651-2700-posn-name.txt), physical lines 6-11.

## Q111: आंजन गाँव के नाम और धार्मिक महत्व के बारे में क्या बताया गया है?

Type: `explanation` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** इसे हनुमान की जन्मस्थली कहा जाता है और हनुमान की माता अंजनी के नाम पर गाँव का नाम आंजन पड़ा।

**Evidence:**

- [mor-2651-2700-posn-name.txt](../corpus/tourism_hindi/mor-2651-2700-posn-name.txt), physical lines 35-42.

## Q112: पालकोट अभयारण्य से कौन-कौन सी नदियाँ बहती हैं और उसमें कौन-सा सिंचाई बाँध है?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** शंख, बांकी, पिंजरा, पाइलमारा और तोरपा नदियाँ; अभयारण्य में टपकारा सिंचाई बाँध है।

**Evidence:**

- [mor-2701-2750-posn-name.txt](../corpus/tourism_hindi/mor-2701-2750-posn-name.txt), physical lines 23-28.

## Q113: नेतरहाट के सूर्यास्त स्थल का क्या नाम है और वह नेतरहाट से कितनी दूर है?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** मेगनोलिया पॉइन्ट; नेतरहाट से 10 किलोमीटर दूर।

**Evidence:**

- [mor-2701-2750-posn-name.txt](../corpus/tourism_hindi/mor-2701-2750-posn-name.txt), physical lines 29-35.

## Q114: खंडोली में कौन-कौन से साहसिक खेल बताए गए हैं?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** वाटर सर्फिंग, पारासेलिंग, पर्वतारोहण और कायाकिंग।

**Evidence:**

- [mor-2751-2800-posn-name.txt](../corpus/tourism_hindi/mor-2751-2800-posn-name.txt), physical lines 8-15.
- [mor-2751-2800-posn-name.txt](../corpus/tourism_hindi/mor-2751-2800-posn-name.txt), physical lines 20-21.

## Q115: जमशेदपुर के तुरीतुमुंग और डिमना लेक की गतिविधियों में क्या अंतर बताया गया है?

Type: `comparison` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** तुरीतुमुंग में पर्वतारोहण, बाउल्डरिंग, फ्रीहैंड क्लाइम्बिंग और रैपलिंग; डिमना लेक में वाटर स्पोर्ट्स और बोटिंग।

**Evidence:**

- [mor-2751-2800-posn-name.txt](../corpus/tourism_hindi/mor-2751-2800-posn-name.txt), physical lines 22-25.

## Q116: जम्मू के अमर महल संग्रहालय में नल-दमयंती से संबंधित किस प्रकार की कला देखी जा सकती है?

Type: `factoid` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** नल-दमयंती की कथा की संपूर्ण मिनिएचर पेंटिंग श्रृंखला।

**Evidence:**

- [mor-2801-2850-posn-name.txt](../corpus/tourism_hindi/mor-2801-2850-posn-name.txt), physical lines 2-7.

## Q117: जम्मू के वीर मार्ग, रघुनाथ बाजार और हरी मार्केट किन वस्तुओं के लिए प्रसिद्ध बताए गए हैं?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** कश्मीरी दस्तकारी, पारंपरिक डोगरा जेवरों और अखरोट सहित विभिन्न मेवों के लिए।

**Evidence:**

- [mor-2801-2850-posn-name.txt](../corpus/tourism_hindi/mor-2801-2850-posn-name.txt), physical lines 8-13.

## Q118: मुबारक मंडी पैलेस की वास्तुकला पर किन शैलियों का प्रभाव है और उसके पिंक हॉल में कौन-सा संग्रहालय है?

Type: `multi_fact` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** राजस्थानी, मुगल और बरोक यूरोपीय शैलियों का प्रभाव; पिंक हॉल में डोगरा कला संग्रहालय है।

**Evidence:**

- [mor-2851-2900-posn-name.txt](../corpus/tourism_hindi/mor-2851-2900-posn-name.txt), physical lines 8-11.

## Q119: पायरटन द्वीपों के मैंग्रोव समुद्री जीवों और पक्षियों के लिए जीवन का स्रोत क्यों कहे गए हैं?

Type: `explanation` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** मैंग्रोव की जड़ों में छोटे जीव पनपते हैं, पत्तियाँ छोटे जलीय जीवों का आहार हैं और पक्षी भी भोजन के लिए इन वनों पर निर्भर रहते हैं।

**Evidence:**

- [mor-2851-2900-posn-name.txt](../corpus/tourism_hindi/mor-2851-2900-posn-name.txt), physical lines 35-45.

## Q120: पायरटन के समुद्री जीवों को देखने के लिए किस प्रकार के जूते पहनने की सलाह है और उसका कारण क्या है?

Type: `explanation` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** ऐसे जूते जो पानी में रहने वाले विषैले जीवों से सुरक्षा दें, क्योंकि दो-तीन फीट गहरे पानी में उतरना पड़ सकता है।

**Evidence:**

- [mor-2901-2950-posn-name.txt](../corpus/tourism_hindi/mor-2901-2950-posn-name.txt), physical lines 36-37.

## Q121: पायरटन जाने से पहले भोजन और पीने के पानी की व्यवस्था क्यों करनी चाहिए?

Type: `travel_planning` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** द्वीप पर भोजन और पीने के पानी का उचित इंतजाम नहीं बताया गया है।

**Evidence:**

- [mor-2901-2950-posn-name.txt](../corpus/tourism_hindi/mor-2901-2950-posn-name.txt), physical lines 42-44.

## Q122: हाई टाइड किस स्थिति को कहते हैं और उस समय नाव चलने में क्या सुविधा होती है?

Type: `explanation` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** समुद्री पानी का स्तर ऊपर उठने को हाई टाइड कहते हैं; पानी इतना बढ़ जाता है कि नाव आसानी से तैर सकती है।

**Evidence:**

- [mor-2951-3000-posn-name.txt](../corpus/tourism_hindi/mor-2951-3000-posn-name.txt), physical lines 2-4.

## Q123: उदयपुर में कौन-सी हस्तशिल्प वस्तुएँ और कपड़े खरीदे जा सकते हैं तथा कौन-से बाजार बताए गए हैं?

Type: `list` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** कठपुतलियाँ, खिलौने, हैंड प्रिंट, बंधेज और बाटिक वस्त्र, चाँदी व लकड़ी का सामान, लोकशैली के गहने, ब्लू पॉटरी और पिछवई; चेतक सर्कल, बापू बाजार, सिटी मार्केट, हाथी पोल, लेक पैलेस रोड और सरकारी हस्तशिल्प एम्पोरियम।

**Evidence:**

- [mor-2951-3000-posn-name.txt](../corpus/tourism_hindi/mor-2951-3000-posn-name.txt), physical lines 41-43.

## Q124: समुद्र से जुड़ी आस्था और प्राकृतिक धरोहरों की तुलना कीजिए: द्वारका को समुद्र से कैसे जोड़ा गया है, पुरी के जगन्नाथ मंदिर और धार्मिक परंपराओं का क्या महत्व बताया गया है, और पायरटन में ज्वार-भाटे के अनुसार समुद्री जीवों को देखने तथा उनके संरक्षण की क्या व्यवस्था है?

Type: `multi_document_synthesis` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** द्वारका को भगवान कृष्ण द्वारा समुद्र के बीच बसाया गया नगर और चार धामों में एक बताया गया है। पुरी बंगाल की खाड़ी के तट पर स्थित है; वहाँ का जगन्नाथ मंदिर प्रमुख तीर्थ है, पुरी को पुरुषोत्तम क्षेत्र कहा गया है और स्रोत आसपास शैव, वैष्णव, शाक्त, जैन तथा बौद्ध परंपराओं के समन्वय का उल्लेख करता है। पायरटन 42 द्वीपों का समूह है; भाटे के समय वहाँ समुद्री जीव देखे जा सकते हैं। इसे 1980 में संरक्षित क्षेत्र घोषित किया गया और दो वर्ष बाद राष्ट्रीय समुद्री उद्यान का दर्जा मिला; प्रवेश से पहले जामनगर स्थित उद्यान कार्यालय की अनुमति लेनी पड़ती है।

**Evidence:**

- [mor-1-50-posn-name.txt](../corpus/tourism_hindi/mor-1-50-posn-name.txt), physical lines 31-34.
- [mor-2051-2100-posn-name.txt](../corpus/tourism_hindi/mor-2051-2100-posn-name.txt), physical lines 8-10.
- [mor-2051-2100-posn-name.txt](../corpus/tourism_hindi/mor-2051-2100-posn-name.txt), physical lines 16-17.
- [mor-2051-2100-posn-name.txt](../corpus/tourism_hindi/mor-2051-2100-posn-name.txt), physical lines 43-43.
- [mor-2851-2900-posn-name.txt](../corpus/tourism_hindi/mor-2851-2900-posn-name.txt), physical lines 34-39.
- [mor-2851-2900-posn-name.txt](../corpus/tourism_hindi/mor-2851-2900-posn-name.txt), physical lines 46-46.

## Q125: कोटमसर, तीरथगढ़ और चित्रकोट को जगदलपुर से दूरी तथा प्राकृतिक बनावट के आधार पर अलग-अलग पहचानिए: कोटमसर की दूरी और लंबाई तथा चूना-पत्थर की संरचनाएँ क्या हैं; तीरथगढ़ किस नदी पर कितनी ऊँचाई से गिरता है; चित्रकोट किस नदी पर है, कितनी दूर है और उसे क्या उपनाम दिया गया है?

Type: `multi_document_comparison` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** कोटमसर जगदलपुर से 30 किलोमीटर दूर है और इसकी लंबाई 4500 मीटर बताई गई है; इसमें स्टलेगटाइट, स्टलेगमाइट और ड्रपिस्टोन संरचनाएँ हैं। तीरथगढ़ जगदलपुर से 35 किलोमीटर दूर, मुनगाबहार नदी पर है और पानी लगभग 300 फुट नीचे गिरता है। चित्रकोट जगदलपुर से 40 किलोमीटर दूर इन्द्रावती नदी पर है और इसे बस्तर का नियाग्रा कहा गया है।

**Evidence:**

- [mor-201-250-posn-name.txt](../corpus/tourism_hindi/mor-201-250-posn-name.txt), physical lines 2-6.
- [mor-151-200-posn-name.txt](../corpus/tourism_hindi/mor-151-200-posn-name.txt), physical lines 33-37.
- [mor-251-300-posn-name.txt](../corpus/tourism_hindi/mor-251-300-posn-name.txt), physical lines 36-38.

## Q126: बोधगया, पावापुरी और बैद्यनाथ धाम के धार्मिक महत्व को अलग-अलग बताइए; हर स्थल से जुड़ा दस्तावेज़ी यात्रा-संकेत भी जोड़ें—बोधगया की नदी और गया से दूरी, पावापुरी की पटना से दूरी, तथा बैद्यनाथ धाम की यात्रा में काँवरियों का जल-स्रोत और पैदल तय की जाने वाली दूरी।

Type: `multi_document_synthesis` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** बोधगया में सिद्धार्थ ने बुद्धत्व प्राप्त किया; यह निरंजना अथवा फल्गु नदी के तट पर गया से 13 किलोमीटर दूर है। पावापुरी जैन धर्म के चौबीसवें तीर्थंकर महावीर की निर्वाणस्थली है और पटना से 90 किलोमीटर दूर बताई गई है। बैद्यनाथ धाम शिव का तीर्थ है; श्रावणी मेले में काँवरिए सुल्तानगंज से गंगाजल लाकर लगभग 100 किलोमीटर पैदल चलते हैं।

**Evidence:**

- [mor-2301-2350-posn-name.txt](../corpus/tourism_hindi/mor-2301-2350-posn-name.txt), physical lines 2-8.
- [mor-2301-2350-posn-name.txt](../corpus/tourism_hindi/mor-2301-2350-posn-name.txt), physical lines 24-26.
- [mor-2301-2350-posn-name.txt](../corpus/tourism_hindi/mor-2301-2350-posn-name.txt), physical lines 48-51.
- [mor-2351-2400-posn-name.txt](../corpus/tourism_hindi/mor-2351-2400-posn-name.txt), physical lines 9-18.

## Q127: समुद्री, झील-आधारित और वन्यजीव पर्यटन में पशु देखने की शर्तों की तुलना कीजिए: पायरटन में किस ज्वार पर समुद्री जीव दिखते हैं और गाइड तथा अनुमति की क्या शर्तें हैं, पेरियार में किस गतिविधि के दौरान किस पशु को देखने का उल्लेख है, और वाल्मीकि में किन प्रमुख जंगली जानवरों का वर्णन है?

Type: `multi_document_comparison` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** पायरटन में भाटे के समय समुद्री जीव देखे जा सकते हैं; दस्तावेज़ गाइड को अनिवार्य बताता है और जामनगर स्थित राष्ट्रीय समुद्री उद्यान कार्यालय से पहले अनुमति लेने को कहता है। पेरियार में नौका-विहार के दौरान तट के घास के मैदानों में हाथियों के झुंड दिखाई देने का उल्लेख है; वहाँ हरिण, बाघ और लघु पुच्छ वानर भी बताए गए हैं। वाल्मीकि में बाघ, तेंदुआ, गैंडा, चीतल, सांभर, नीलगाय और हिरण का वर्णन है।

**Evidence:**

- [mor-2851-2900-posn-name.txt](../corpus/tourism_hindi/mor-2851-2900-posn-name.txt), physical lines 34-39.
- [mor-2851-2900-posn-name.txt](../corpus/tourism_hindi/mor-2851-2900-posn-name.txt), physical lines 46-46.
- [mor-2901-2950-posn-name.txt](../corpus/tourism_hindi/mor-2901-2950-posn-name.txt), physical lines 8-9.
- [mor-651-700-posn-name.txt](../corpus/tourism_hindi/mor-651-700-posn-name.txt), physical lines 30-34.
- [mor-1751-1800-posn-name.txt](../corpus/tourism_hindi/mor-1751-1800-posn-name.txt), physical lines 30-35.

## Q128: माट्टुपेट्टि के इंडो-स्विस डेयरी फार्म की पर्यटक-सुविधाओं का विवरण दीजिए: कुल कितनी गोशालाएँ हैं और कितनी खुली हैं, बाँध या सरोवर पर कौन-सी गतिविधि उपलब्ध है, और मुन्नार की ऊँचाई के बारे में दोनों दस्तावेज़ों में क्या अलग-अलग आँकड़े दिए गए हैं?

Type: `multi_document_synthesis` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** फार्म में 11 आधुनिक गोशालाएँ हैं, जिनमें से तीन पर्यटकों के लिए खुली बताई गई हैं; माट्टुपेट्टि सरोवर में नौका-विहार की व्यवस्था है। मुन्नार की ऊँचाई एक दस्तावेज़ में 1600 मीटर और दूसरे में 1524 मीटर दी गई है। स्रोत इन आँकड़ों के अंतर का कारण नहीं बताते, इसलिए किसी एक को निश्चित सही नहीं चुनना चाहिए।

**Evidence:**

- [mor-551-600-posn-name.txt](../corpus/tourism_hindi/mor-551-600-posn-name.txt), physical lines 37-43.
- [mor-551-600-posn-name.txt](../corpus/tourism_hindi/mor-551-600-posn-name.txt), physical lines 44-47.
- [mor-2001-2050-posn-name.txt](../corpus/tourism_hindi/mor-2001-2050-posn-name.txt), physical lines 1-4.

## Q129: गंगोत्री क्षेत्र की तीर्थयात्रा के मौसमी और यात्रा-संबंधी संकेत जोड़िए: गंगाजी का शीतकालीन निवास कहाँ है और डोली कब प्रस्थान करती है, गंगोत्री की ऊँचाई तथा मंदिर के दर्शन-समय के दो खंड क्या हैं, और हर की दून जाने वाले दोनों मार्ग किस स्थान तक पहुँचते हैं?

Type: `multi_document_synthesis` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** गंगाजी का शीतकालीन निवास मुखिमठ यानी मुखबा है; अक्षय तृतीया से एक दिन पहले डोली वहाँ से गंगोत्री के लिए निकलती है। गंगोत्री समुद्र तल से 3200 मीटर ऊँची है और मंदिर के पट सुबह 6:15 से दोपहर 2 बजे तथा फिर 3 बजे से रात 9:30 बजे तक खुलते हैं। हर की दून के दोनों वर्णित मार्ग पुरोला तक पहुँचते हैं।

**Evidence:**

- [mor-1901-1950-posn-name.txt](../corpus/tourism_hindi/mor-1901-1950-posn-name.txt), physical lines 40-46.
- [mor-1951-2000-posn-name.txt](../corpus/tourism_hindi/mor-1951-2000-posn-name.txt), physical lines 1-5.
- [mor-1951-2000-posn-name.txt](../corpus/tourism_hindi/mor-1951-2000-posn-name.txt), physical lines 16-18.

## Q130: किलिमानूर राजमहल का राजा रवि वर्मा से संबंध स्पष्ट कीजिए—उनका जन्म कहाँ हुआ और प्रथम गुरु कौन थे—फिर स्रोत में दी गई राजमहल से रेलवे स्टेशन और हवाई अड्डे की दूरियों की तुलना करके बताइए कि दोनों में कितना अंतर है।

Type: `multi_document_reasoning` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** राजा रवि वर्मा का जन्म किलिमानूर राजमहल में हुआ और उनके प्रथम गुरु उनके मामा राज वर्मा थे। राजमहल तिरुवनन्तपुरम रेलवे स्टेशन से 39 किलोमीटर और अंतरराष्ट्रीय हवाई अड्डे से 46 किलोमीटर दूर बताया गया है; हवाई अड्डा 7 किलोमीटर अधिक दूर है।

**Evidence:**

- [mor-951-1000-posn-name.txt](../corpus/tourism_hindi/mor-951-1000-posn-name.txt), physical lines 37-40.
- [mor-651-700-posn-name.txt](../corpus/tourism_hindi/mor-651-700-posn-name.txt), physical lines 48-49.

## Q131: तीरथगढ़ और चित्रकोट जलप्रपातों को जगदलपुर से दूरी, नदी और जलप्रपात की विशेषता के आधार पर तुलना कीजिए: कौन-सा किस नदी पर है, दोनों कितनी दूर बताए गए हैं, तीरथगढ़ का पानी कितनी ऊँचाई से गिरता है और चित्रकोट का प्रचलित उपनाम क्या है?

Type: `multi_document_comparison` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** तीरथगढ़ जगदलपुर से 35 किलोमीटर दूर मुनगाबहार नदी पर है और पानी लगभग 300 फुट नीचे गिरता है। चित्रकोट जगदलपुर से 40 किलोमीटर दूर इन्द्रावती नदी पर है और उसे बस्तर का नियाग्रा कहा जाता है।

**Evidence:**

- [mor-151-200-posn-name.txt](../corpus/tourism_hindi/mor-151-200-posn-name.txt), physical lines 33-37.
- [mor-251-300-posn-name.txt](../corpus/tourism_hindi/mor-251-300-posn-name.txt), physical lines 36-38.

## Q132: पेरियार और वाल्मीकि के वन्यजीवों की तुलना करें: दोनों में कौन-सी प्रजातियाँ साझा हैं और कौन-सी अलग; पेरियार में किस गतिविधि के दौरान किस पशु को देखने का विशेष उल्लेख है, तथा वाल्मीकि को पार्क और बाघ परियोजना का दर्जा किन वर्षों में मिला?

Type: `multi_document_comparison` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** दोनों में बाघ और हिरण का उल्लेख साझा है। पेरियार में हाथी और लघु पुच्छ वानर भी बताए गए हैं तथा नौका-विहार के दौरान घास के मैदानों में हाथियों के झुंड दिखने का उल्लेख है। वाल्मीकि में तेंदुआ, गैंडा, चीतल, सांभर और नीलगाय भी बताए गए हैं। वहाँ बाघ परियोजना 1973 में शुरू हुई और अभयारण्य को 1989 में राष्ट्रीय उद्यान का दर्जा मिला।

**Evidence:**

- [mor-651-700-posn-name.txt](../corpus/tourism_hindi/mor-651-700-posn-name.txt), physical lines 30-34.
- [mor-1751-1800-posn-name.txt](../corpus/tourism_hindi/mor-1751-1800-posn-name.txt), physical lines 30-35.

## Q133: चंडीगढ़ और रांची के रॉक गार्डनों में अंतर स्पष्ट कीजिए: चंडीगढ़ वाले बगीचे के निर्माता और उसमें प्रयुक्त सामग्री क्या थी, जबकि रांची वाले बगीचे का स्थान किस बाँध के सापेक्ष बताया गया है और वहाँ कौन-सी कलात्मक चीजें देखने को मिलती हैं?

Type: `entity_disambiguation` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** चंडीगढ़ का रॉक गार्डन नेकचंद ने टूटी-फूटी घरेलू और कचरे में पड़ी वस्तुओं से बनाया। रांची का रॉक गार्डन कांके बाँध के पीछे है; वहाँ फव्वारे और मूर्तिशिल्प का उल्लेख है।

**Evidence:**

- [mor-1401-1450-posn-name.txt](../corpus/tourism_hindi/mor-1401-1450-posn-name.txt), physical lines 32-34.
- [mor-1801-1850-posn-name.txt](../corpus/tourism_hindi/mor-1801-1850-posn-name.txt), physical lines 17-21.

## Q134: मुन्नार की ऊँचाई पर दोनों दस्तावेज़ों के आँकड़े समान हैं या नहीं? प्रत्येक स्रोत का आँकड़ा बताइए, उनके बीच का अंतर निकालिए, और क्या दिए गए पाठ से किसी एक को सही ठहराया जा सकता है?

Type: `source_conflict` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** आँकड़े समान नहीं हैं: mor-551-600-posn-name.txt में 1600 मीटर और mor-2001-2050-posn-name.txt में 1524 मीटर है। अंतर 76 मीटर है। दस्तावेज़ इस अंतर का कारण नहीं बताते, इसलिए इनमें से किसी एक को निश्चित सही नहीं ठहराया जा सकता।

**Evidence:**

- [mor-551-600-posn-name.txt](../corpus/tourism_hindi/mor-551-600-posn-name.txt), physical lines 44-47.
- [mor-2001-2050-posn-name.txt](../corpus/tourism_hindi/mor-2001-2050-posn-name.txt), physical lines 1-4.

## Q135: खंडोली की गिरिडीह से दूरी के दोनों दस्तावेज़ी आँकड़े बताइए, उनके बीच कितने किलोमीटर का अंतर है, और क्या पाठ उस अंतर का कारण बताता है?

Type: `source_conflict` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** mor-2501-2550-posn-name.txt में खंडोली को गिरिडीह से आठ किलोमीटर उत्तर और mor-2751-2800-posn-name.txt में दस किलोमीटर दूर बताया गया है। अंतर दो किलोमीटर है; दस्तावेज़ कारण स्पष्ट नहीं करते।

**Evidence:**

- [mor-2501-2550-posn-name.txt](../corpus/tourism_hindi/mor-2501-2550-posn-name.txt), physical lines 46-48.
- [mor-2751-2800-posn-name.txt](../corpus/tourism_hindi/mor-2751-2800-posn-name.txt), physical lines 8-10.

## Q136: पटनीटॉप की जम्मू से दूरी पर दोनों दस्तावेज़ों में क्या अंतर है? स्रोत के अनुसार दोनों संख्याएँ बताइए, अंतर की गणना कीजिए और स्पष्ट कीजिए कि पाठ किसे वर्तमान या अधिक विश्वसनीय घोषित करता है या नहीं।

Type: `source_conflict` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** mor-1301-1350-posn-name.txt में 122 किलोमीटर और mor-2851-2900-posn-name.txt में 110 किलोमीटर लिखा है; अंतर 12 किलोमीटर है। पाठ किसी एक आँकड़े को वर्तमान या अधिक विश्वसनीय घोषित नहीं करता।

**Evidence:**

- [mor-1301-1350-posn-name.txt](../corpus/tourism_hindi/mor-1301-1350-posn-name.txt), physical lines 14-18.
- [mor-2851-2900-posn-name.txt](../corpus/tourism_hindi/mor-2851-2900-posn-name.txt), physical lines 18-20.

## Q137: किन्नौर के रिकांगपिओ और लाहुल-स्पिति के केलांग बाजारों की भूमिका तथा खरीदारी की तुलना कीजिए: किसे मुख्य बाजार या बड़ा व्यापारिक केंद्र बताया गया है, कौन-सी वस्तु दोनों जगहों पर समान है और किन वस्तुओं का उल्लेख केवल एक स्थान के लिए है?

Type: `multi_document_comparison` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** रिकांगपिओ खरीदारी का मुख्य बाजार है और केलांग लाहुल-स्पिति का सबसे बड़ा व्यापारिक केंद्र तथा मुख्य बाजार है। ऊनी वस्त्र/कपड़े दोनों जगहों के लिए बताए गए हैं। रिकांगपिओ के संदर्भ में सूखे मेवे और केलांग के संदर्भ में बौद्ध मूर्तियाँ तथा सजावटी चीजें अतिरिक्त रूप से दी गई हैं।

**Evidence:**

- [mor-1201-1250-posn-name.txt](../corpus/tourism_hindi/mor-1201-1250-posn-name.txt), physical lines 26-33.
- [mor-1251-1300-posn-name.txt](../corpus/tourism_hindi/mor-1251-1300-posn-name.txt), physical lines 1-1.

## Q138: ग्वालियर के गूजरी महल के निर्माण का संबंध किस राजा और रानी से था, और अगले दस्तावेज़ में उसके संग्रहालय की कौन-सी दुर्लभ मूर्ति विशेष रूप से देखने योग्य बताई गई है?

Type: `file_boundary_synthesis` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** राजा मानसिंह तोमर ने गूजरी महल रानी मृगनयनी के प्रेम की स्मृति में बनवाया था। उसके संग्रहालय में ग्यारसपुर की शालभंजिका की मूर्ति विशेष दर्शनीय बताई गई है।

**Evidence:**

- [mor-2151-2200-posn-name.txt](../corpus/tourism_hindi/mor-2151-2200-posn-name.txt), physical lines 52-53.
- [mor-2201-2250-posn-name.txt](../corpus/tourism_hindi/mor-2201-2250-posn-name.txt), physical lines 1-2.

## Q139: नालंदा, बोधगया और पावापुरी को उनकी अलग ऐतिहासिक-धार्मिक भूमिकाओं से पहचानिए: नालंदा के संस्थापक और शिक्षा-काल का उल्लेख क्या है, बोधगया में सिद्धार्थ के साथ क्या घटना जुड़ी है और वह किस नदी के पास है, तथा पावापुरी किस तीर्थंकर की निर्वाणस्थली है और पटना से कितनी दूर है?

Type: `multi_document_synthesis` · Language: `hi` · Expected behavior: `answerable`

**Reference answer:** नालंदा विश्वविद्यालय को गुप्त शासक कुमारगुप्त प्रथम ने पाँचवीं सदी में बनवाया था और वहाँ लगभग 700 वर्ष शिक्षा चली। बोधगया में सिद्धार्थ बुद्ध बने; यह निरंजना अथवा फल्गु नदी के तट पर है। पावापुरी जैन धर्म के चौबीसवें तीर्थंकर महावीर की निर्वाणस्थली है और पटना से 90 किलोमीटर दूर बताई गई है।

**Evidence:**

- [mor-1751-1800-posn-name.txt](../corpus/tourism_hindi/mor-1751-1800-posn-name.txt), physical lines 6-11.
- [mor-2301-2350-posn-name.txt](../corpus/tourism_hindi/mor-2301-2350-posn-name.txt), physical lines 2-8.
- [mor-2301-2350-posn-name.txt](../corpus/tourism_hindi/mor-2301-2350-posn-name.txt), physical lines 24-26.
- [mor-2301-2350-posn-name.txt](../corpus/tourism_hindi/mor-2301-2350-posn-name.txt), physical lines 48-51.

## Q140: दस्तावेज़ों में एक से अधिक रॉक गार्डन हैं। सही उत्तर देने से पहले स्पष्ट कीजिए कि आप चंडीगढ़ वाले की पहचान, निर्माता और निर्माण-सामग्री पूछ रहे हैं या रांची वाले की जगह और पास के बाँध के बारे में जानना चाहते हैं।

Type: `ambiguous_query` · Language: `hi` · Expected behavior: `needs_clarification`

**Reference answer:** दस्तावेज़ों में दो स्थल हैं। क्या आपका आशय चंडीगढ़ के रॉक गार्डन से है, जिसे नेकचंद ने पुनःप्रयुक्त घरेलू और कचरे की वस्तुओं से बनाया, या रांची के रॉक गार्डन से, जो कांके बाँध के पीछे है?

**Evidence:**

- [mor-1401-1450-posn-name.txt](../corpus/tourism_hindi/mor-1401-1450-posn-name.txt), physical lines 32-34.
- [mor-1801-1850-posn-name.txt](../corpus/tourism_hindi/mor-1801-1850-posn-name.txt), physical lines 17-21.

## Q141: 27 अक्टूबर 2026 को बेक्कल समुद्रतट का वर्तमान प्रवेश शुल्क कितना है?

Type: `current_information` · Language: `hi` · Expected behavior: `unanswerable`

**Reference answer:** दस्तावेज़ से 27 अक्टूबर 2026 का वर्तमान शुल्क निर्धारित नहीं किया जा सकता। उसमें दिए पुराने एक रुपये के शुल्क को वर्तमान नहीं बताना चाहिए।

**Reason to abstain:** Corpus contains an undated historical fee, not a verified fee for the requested date.

## Q142: 27 अक्टूबर 2026 को पायरटन द्वीप पर ज्वार चढ़ने और उतरने का सटीक समय क्या है?

Type: `current_information` · Language: `hi` · Expected behavior: `unanswerable`

**Reference answer:** इन दस्तावेज़ों में उस तारीख की ज्वार-भाटा समय-सारणी नहीं है।

**Reason to abstain:** General tidal descriptions do not supply a date-specific tidal timetable.

## Q143: नवंबर 2026 के पहले सप्ताह के लिए सांगला में किस होटल में कमरा उपलब्ध है और उसकी वर्तमान प्रति रात कीमत क्या है?

Type: `live_availability` · Language: `hi` · Expected behavior: `unanswerable`

**Reference answer:** दस्तावेज़ों में नवंबर 2026 के लिए होटल की लाइव उपलब्धता और वर्तमान कमरे की कीमत नहीं दी गई है।

**Reason to abstain:** Live hotel inventory and date-specific rates are absent.

## Q144: कोटमसर गुफा के प्रवेश द्वार के भौगोलिक निर्देशांक क्या हैं?

Type: `missing_detail` · Language: `hi` · Expected behavior: `unanswerable`

**Reference answer:** इन दस्तावेज़ों में कोटमसर गुफा के प्रवेश द्वार के सटीक भौगोलिक निर्देशांक नहीं दिए गए हैं।

**Reason to abstain:** A distance from Jagdalpur does not determine exact entrance coordinates.

## Q145: पेरियार में सफारी की ऑनलाइन बुकिंग के लिए आधिकारिक वेबसाइट का पूरा पता क्या है?

Type: `missing_detail` · Language: `hi` · Expected behavior: `unanswerable`

**Reference answer:** दस्तावेज़ में पेरियार की सफारी के लिए ऑनलाइन बुकिंग की आधिकारिक वेबसाइट का पता नहीं दिया गया है।

**Reason to abstain:** No official online safari-booking URL is supplied by the corpus.

## Q146: 2026 में किन्नौर की सटीक वर्तमान जनसंख्या कितनी है?

Type: `current_information` · Language: `hi` · Expected behavior: `unanswerable`

**Reference answer:** दस्तावेज़ों में किन्नौर की 2026 की सटीक वर्तमान जनसंख्या नहीं है।

**Reason to abstain:** A current Kinnaur population figure for 2026 is absent.

## Q147: 27 अक्टूबर 2026 को विदेशी वयस्क पर्यटक के लिए ताजमहल का प्रवेश शुल्क कितना है?

Type: `current_information` · Language: `hi` · Expected behavior: `unanswerable`

**Reference answer:** दस्तावेज़ों में उस तारीख के लिए विदेशी वयस्क पर्यटक का ताजमहल प्रवेश शुल्क नहीं दिया गया है।

**Reason to abstain:** Date-specific foreign visitor ticket pricing is absent.

## Q148: अंडमान में शुरुआती लोगों के स्कूबा डाइविंग कोर्स की वर्तमान फीस कितनी है?

Type: `outside_corpus` · Language: `hi` · Expected behavior: `unanswerable`

**Reference answer:** इन दस्तावेज़ों में अंडमान के स्कूबा डाइविंग कोर्स की वर्तमान फीस की जानकारी नहीं है।

**Reason to abstain:** The requested course and current fee are outside the supplied corpus.

## Q149: अक्टूबर 2026 में नालंदा विश्वविद्यालय के वर्तमान कुलपति कौन हैं?

Type: `current_information` · Language: `hi` · Expected behavior: `unanswerable`

**Reference answer:** दस्तावेज़ में प्राचीन नालंदा का इतिहास है, अक्टूबर 2026 के वर्तमान कुलपति का नाम नहीं है।

**Reason to abstain:** Historical university descriptions do not identify the current office-holder.

## Q150: कोटमसर गुफा के भीतर स्थित मेट्रो स्टेशन का नाम क्या है?

Type: `unsupported_premise` · Language: `hi` · Expected behavior: `unanswerable`

**Reference answer:** दस्तावेज़ों में कोटमसर गुफा के भीतर मेट्रो स्टेशन होने का कोई प्रमाण या नाम नहीं है। प्रश्न की इस धारणा को स्वीकार कर स्टेशन का नाम नहीं गढ़ना चाहिए।

**Reason to abstain:** The question assumes a facility whose existence is not supported by the corpus.
