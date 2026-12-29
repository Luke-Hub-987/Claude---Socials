"""clip-titles.md is the one place titles live; this adds the cuts and pictures and writes clips.json"""
import re, json
T = dict(re.findall(r'^## (C\d+)\ntitle: (.+)$', open('clip-titles.md').read(), re.M)); R = dict(re.findall(r'^## (C\d+)\ntitle: .+\nred: (.+)$', open('clip-titles.md').read(), re.M))
C = [
 ('C1', 'secret-entry', [[1831.35,1843.0],[1849.6,1909.4]], [('p:bibs','THE START LINE',0,3.5),('p:night','A 62K NIGHT RACE',1878.0,4)]),
 ('C2', '62k-on-40k', [[874.5,903.9],[343.6,359.4]], [('p:glenmalure','62K TO GLENMALURE',0,3.5),('c:race','',885.0,5),('c:nosigns','',352.0,5)]),
 ('C3', 'lost-mam-turks', [[447.8,480.3],[410.1,422.5]], [('p:mam','THE MAM TURKS',0,4),('p:fog','NO PATH, NO SIGNS',462.0,4)]),
 ('C4', 'best-pint', [[1306.1,1312.2],[1323.6,1351.7]], [('p:pint','AFTER THE MAM TURKS',0,3.5),('p:mam','THE MAM TURKS',1329.0,4)]),
 ('C5', 'till-4am', [[1203.3,1251.6],[1276.8,1302.4]], [('c:hang','',0,5)]),
 ('C6', 'couldnt-run-5k', [[554.8,577.6],[579.8,603.2]], [('p:night','A 100K IN KERRY',0,3.5),('c:hammy','',561.5,5)]),
 ('C7', '15-gels', [[1956.8,2014.0],[2036.2,2060.0]], [('c:g15','',0,5),('c:g60','',2045.0,6)]),
 ('C8', 'plan-stops-32k', [[946.6,991.6],[994.6,1009.0],[1053.4,1059.3]], [('c:last10','',0,5)]),
 ('C9', 'gaa-salad', [[2390.8,2416.0],[2418.6,2433.0],[2505.6,2525.6],[2535.0,2562.75],[2571.0,2580.1]], [('p:gaa','FIRST NIGHT BACK',0,4),('p:salad','12:00, NO BREAD',2422.5,3.5),('c:s1tl','',2508.0,6.5),('c:s1fix','',2553.0,6)]),
 ('C10', '18k-black-coffee', [[2600.4,2615.8],[2636.3,2646.9],[2672.4,2691.6],[2807.3,2832.4],[2848.0,2864.6]], [('p:tired2','',0,0),('p:coffee','BREAKFAST',2676.7,4),('c:s2tl','',2683.0,6.5),('c:s2fix','',2812.5,6.5)]),
 ('C11', 'hyrox-roll', [[2872.4,2887.6],[2899.4,2910.3],[2946.4,2967.9],[3051.6,3071.6]], [('p:hyrox','HIS FIRST HYROX',0,4),('p:hyroxrun','10K IN 40 MINUTES',2903.5,3.5),('p:roll','45 MINUTES BEFORE',2950.5,4),('c:s3tl','',2960.0,6),('c:s3fix','',3057.0,6)]),
 ('C12', 'no-finish-line', [[3154.1,3192.4],[3214.6,3216.4]], [('p:yards','A BACKYARD ULTRA',0,3.5),('p:bibs','6.7K AN HOUR TILL 1 IS LEFT',3177.0,4)]),
 ('C13', 'fast-swimmers', [[2066.2,2118.4],[2181.3,2198.5]], [('p:swim','THE SWIM START',0,3.5),('c:eight','',2190.5,5.5)]),
 ('C14', 'treadmill-knee', [[82.0,145.3]], [('p:tread','TRAINING INDOORS',0,3.5),('c:cadence','',133.0,5.5)]),
]
O = [dict(id=f'{i.lower()}-{s}', title=T[i], red=R[i], ranges=r, media=[m for m in md if m[3]]) for i, s, r, md in C]
json.dump(O, open('clips.json', 'w'), indent=1); print(len(O))
