// Kush Atlas 3D stage: a cel-shaded journey along the Nile, Kerma → Napata → Meroe.
// The camera follows the page's scroll; the pointer tilts it a little. The body's data-scene
// picks the route (journey, kerma, napata, meroe, heroes). Without WebGL, or with reduced motion,
// the page keeps its drawn fallback scene.
import * as THREE from "https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js";

const body = document.body;
const canvas = document.getElementById("stage");
const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;

function webgl() {
  try {
    const test = document.createElement("canvas");
    return Boolean(test.getContext("webgl2") || test.getContext("webgl"));
  } catch {
    return false;
  }
}

// Add ?debug3d to the address to see why the stage did or did not start.
function report(text) {
  if (!location.search.includes("debug3d")) return;
  const note = document.createElement("p");
  note.id = "debug3d";
  note.textContent = `3D: ${text}`;
  note.style.cssText = "position:fixed;left:1rem;bottom:1rem;z-index:9;background:#000;color:#f5da92;padding:.5rem;font:14px monospace";
  document.body.append(note);
}

if (!canvas) {
  report("no canvas");
} else if (reduced) {
  report("reduced motion");
} else if (!webgl()) {
  report("no WebGL");
} else {
  try {
    start();
    report("running");
  } catch (error) {
    report(`error ${error.message}`);
    document.body.classList.remove("has-3d");
  }
}

function start() {
  const small = innerWidth < 760;
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: !small, powerPreference: "high-performance" });
  renderer.setPixelRatio(Math.min(devicePixelRatio, small ? 1.25 : 1.6));
  renderer.outputColorSpace = THREE.SRGBColorSpace;

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(48, innerWidth / innerHeight, 1, 4000);
  scene.fog = new THREE.Fog(0x1b120a, 260, 1300);

  // Toon shading with three steps, the Nubian Shadow look: full light, mid shadow, deep shadow.
  const steps = new Uint8Array([70, 150, 255]);
  const ramp = new THREE.DataTexture(steps, steps.length, 1, THREE.RedFormat);
  ramp.minFilter = ramp.magFilter = THREE.NearestFilter;
  ramp.needsUpdate = true;
  const toon = (color) => new THREE.MeshToonMaterial({ color, gradientMap: ramp });
  const ink = new THREE.MeshBasicMaterial({ color: 0x140a04, side: THREE.BackSide });

  // Warm-black outline: an inverted hull a little larger than the mesh.
  function outlined(geometry, material, scale = 1.04) {
    const group = new THREE.Group();
    const mesh = new THREE.Mesh(geometry, material);
    const hull = new THREE.Mesh(geometry, ink);
    hull.scale.setScalar(scale);
    group.add(hull, mesh);
    return group;
  }

  const hemi = new THREE.HemisphereLight(0xffe2b0, 0x3a2410, 1.1);
  const sun = new THREE.DirectionalLight(0xffd59a, 2.4);
  sun.position.set(-300, 260, 200);
  scene.add(hemi, sun);

  // Ground: low dunes, flattened by the river and at each site.
  const sites = { kerma: new THREE.Vector3(0, 0, 0), napata: new THREE.Vector3(90, 0, -330), meroe: new THREE.Vector3(-30, 0, -700) };
  const river = new THREE.CatmullRomCurve3([
    new THREE.Vector3(-70, 0, 260), new THREE.Vector3(-75, 0, 40), new THREE.Vector3(-55, 0, -160),
    new THREE.Vector3(-10, 0, -300), new THREE.Vector3(-70, 0, -470), new THREE.Vector3(-130, 0, -640),
    new THREE.Vector3(-150, 0, -900), new THREE.Vector3(-120, 0, -1200)
  ]);
  const riverPoints = river.getSpacedPoints(160);
  const distToRiver = (x, z) => {
    let best = Infinity;
    for (const p of riverPoints) best = Math.min(best, (p.x - x) ** 2 + (p.z - z) ** 2);
    return Math.sqrt(best);
  };

  const ground = new THREE.PlaneGeometry(2400, 2400, small ? 110 : 180, small ? 110 : 180);
  ground.rotateX(-Math.PI / 2);
  const pos = ground.attributes.position;
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i);
    const z = pos.getZ(i) - 400;
    pos.setZ(i, z);
    let y = Math.sin(x * 0.012) * 6 + Math.sin(z * 0.009 + 1.3) * 7 + Math.sin((x + z) * 0.03) * 2;
    const r = distToRiver(x, z);
    y *= THREE.MathUtils.smoothstep(r, 25, 110);
    y -= THREE.MathUtils.smoothstep(40 - r, 0, 25) * 3;
    for (const s of Object.values(sites)) {
      const d = Math.hypot(x - s.x, z - s.z);
      y *= THREE.MathUtils.smoothstep(d, 60, 150);
    }
    pos.setY(i, y);
  }
  ground.computeVertexNormals();
  scene.add(new THREE.Mesh(ground, toon(0xc48a4a)));

  // The Nile and its green banks.
  const ribbon = (width, y, color) => {
    const pts = river.getSpacedPoints(220);
    const verts = [];
    const idx = [];
    pts.forEach((p, i) => {
      const next = pts[Math.min(i + 1, pts.length - 1)];
      const prev = pts[Math.max(i - 1, 0)];
      const dir = new THREE.Vector3().subVectors(next, prev).normalize();
      const side = new THREE.Vector3(-dir.z, 0, dir.x).multiplyScalar(width / 2);
      verts.push(p.x + side.x, y, p.z + side.z, p.x - side.x, y, p.z - side.z);
      if (i < pts.length - 1) idx.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2);
    });
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.Float32BufferAttribute(verts, 3));
    g.setIndex(idx);
    g.computeVertexNormals();
    return new THREE.Mesh(g, color);
  };
  scene.add(ribbon(90, -1.2, toon(0x5e7a34)));
  const water = new THREE.MeshToonMaterial({ color: 0x3f7f96, gradientMap: ramp, transparent: true, opacity: 0.92 });
  scene.add(ribbon(34, -0.6, water));

  // Palms along the banks.
  const trunk = new THREE.CylinderGeometry(0.5, 0.8, 1, 5);
  const crown = new THREE.ConeGeometry(4.5, 3, 7);
  const trunkMat = toon(0x5a3a1e);
  const leafMat = toon(0x4e7c3f);
  const palmCount = small ? 70 : 150;
  const trunks = new THREE.InstancedMesh(trunk, trunkMat, palmCount);
  const crowns = new THREE.InstancedMesh(crown, leafMat, palmCount);
  const m = new THREE.Matrix4();
  for (let i = 0; i < palmCount; i++) {
    const p = river.getPointAt(Math.random());
    const side = Math.random() < 0.5 ? -1 : 1;
    const x = p.x + side * (22 + Math.random() * 22);
    const z = p.z + (Math.random() - 0.5) * 20;
    const h = 9 + Math.random() * 7;
    m.compose(new THREE.Vector3(x, h / 2, z), new THREE.Quaternion(), new THREE.Vector3(1, h, 1));
    trunks.setMatrixAt(i, m);
    m.compose(new THREE.Vector3(x, h + 0.5, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(Math.PI, Math.random(), 0)), new THREE.Vector3(1, 1, 1));
    crowns.setMatrixAt(i, m);
  }
  scene.add(trunks, crowns);

  // Kerma: the Western Deffufa, one flat-topped mud-brick block, with low houses and round huts.
  const kerma = new THREE.Group();
  const deff = new THREE.BoxGeometry(50, 18, 25);
  const dp = deff.attributes.position;
  for (let i = 0; i < dp.count; i++) {
    if (dp.getY(i) > 0) {
      dp.setX(i, dp.getX(i) * 0.95);
      dp.setZ(i, dp.getZ(i) * 0.92);
    }
  }
  deff.computeVertexNormals();
  const deffufa = outlined(deff, toon(0x9c5c32), 1.03);
  deffufa.position.y = 9;
  kerma.add(deffufa);
  const mud = toon(0xa86b3c);
  const thatch = toon(0x8a6a3a);
  for (let i = 0; i < (small ? 40 : 80); i++) {
    const a = Math.random() * Math.PI * 2;
    const r = 34 + Math.random() * 60;
    const x = Math.cos(a) * r;
    const z = Math.sin(a) * r;
    if (Math.random() < 0.35) {
      const hut = new THREE.Group();
      hut.add(new THREE.Mesh(new THREE.CylinderGeometry(2.6, 2.6, 3, 9), mud));
      const roof = new THREE.Mesh(new THREE.ConeGeometry(3.4, 3.2, 9), thatch);
      roof.position.y = 3;
      hut.add(roof);
      hut.position.set(x, 1.5, z);
      kerma.add(hut);
    } else {
      const w = 4 + Math.random() * 5;
      const house = new THREE.Mesh(new THREE.BoxGeometry(w, 3, 4 + Math.random() * 4), mud);
      house.position.set(x, 1.5, z);
      house.rotation.y = Math.round(Math.random()) * 0.3;
      kerma.add(house);
    }
  }
  kerma.position.copy(sites.kerma);
  scene.add(kerma);

  // Napata: Jebel Barkal, a flat-topped mesa with its free-standing pinnacle, the Amun temple
  // at its foot and small steep pyramids nearby.
  const napata = new THREE.Group();
  const foot = new THREE.Shape();
  [[-70, -24], [-40, -30], [30, -28], [72, -18], [70, 22], [20, 30], [-50, 26], [-74, 8]].forEach(([x, y], i) =>
    i ? foot.lineTo(x, y) : foot.moveTo(x, y)
  );
  const mesaGeo = new THREE.ExtrudeGeometry(foot, { depth: 52, bevelEnabled: false });
  mesaGeo.rotateX(-Math.PI / 2);
  const mp = mesaGeo.attributes.position;
  for (let i = 0; i < mp.count; i++) {
    if (mp.getY(i) > 1) {
      mp.setX(i, mp.getX(i) * 0.9);
      mp.setZ(i, mp.getZ(i) * 0.86);
    }
  }
  mesaGeo.computeVertexNormals();
  const sandstone = toon(0x8f5a2e);
  napata.add(outlined(mesaGeo, sandstone, 1.015));
  const pin = new THREE.CylinderGeometry(3.2, 6.5, 70, 6);
  const pinnacle = outlined(pin, toon(0x7a4a24), 1.05);
  pinnacle.position.set(66, 35, 8);
  napata.add(pinnacle);
  const templeMat = toon(0xd2a46a);
  const temple = new THREE.Group();
  const court = new THREE.Mesh(new THREE.BoxGeometry(46, 6, 18), templeMat);
  court.position.y = 3;
  temple.add(court);
  for (let i = 0; i < 2; i++) {
    const pylon = new THREE.Mesh(new THREE.BoxGeometry(8, 13, 4), templeMat);
    pylon.position.set(-27, 6.5, i ? 6 : -6);
    temple.add(pylon);
  }
  for (let i = 0; i < 10; i++) {
    const ram = new THREE.Mesh(new THREE.BoxGeometry(3, 2.5, 1.6), templeMat);
    ram.position.set(-36 - i * 5, 1.25, i % 2 ? 7 : -7);
    temple.add(ram);
  }
  temple.position.set(-20, 0, 52);
  temple.rotation.y = -0.15;
  napata.add(temple);
  napata.position.copy(sites.napata);
  scene.add(napata);

  // A steep Kushite pyramid with its offering chapel on the east side.
  const pyrMat = toon(0xb0763e);
  function pyramid(size) {
    const g = new THREE.Group();
    const geo = new THREE.ConeGeometry(size, size * 2, 4, 1);
    geo.rotateY(Math.PI / 4);
    const p = outlined(geo, pyrMat, 1.04);
    p.position.y = size;
    g.add(p);
    const chapel = new THREE.Mesh(new THREE.BoxGeometry(size * 0.6, size * 0.7, size * 0.9), pyrMat);
    chapel.position.set(size * 1.05, size * 0.35, 0);
    g.add(chapel);
    return g;
  }
  [[-120, 40], [-138, 60], [-104, 70], [-150, 28], [-128, 92], [-92, 98]].forEach(([x, z], i) => {
    const p = pyramid(5 + (i % 3));
    p.position.set(sites.napata.x + x, 0, sites.napata.z + z);
    scene.add(p);
  });

  // Meroe: rows of steep pyramids on low ridges.
  const meroe = new THREE.Group();
  for (let row = 0; row < 3; row++) {
    for (let i = 0; i < (small ? 7 : 11); i++) {
      const size = 4 + Math.random() * 3.5;
      const p = pyramid(size);
      p.position.set(i * 15 - 70 + Math.random() * 4, row * 2, row * 26 - 26 + Math.random() * 5);
      meroe.add(p);
    }
  }
  meroe.position.copy(sites.meroe);
  scene.add(meroe);

  // The series' three children at Meroe, in their fixed colours.
  const heroes = new THREE.Group();
  const kid = (height, skin, top, legs) => {
    const g = new THREE.Group();
    const torso = outlined(new THREE.CapsuleGeometry(height * 0.17, height * 0.32, 4, 10), toon(top), 1.08);
    torso.position.y = height * 0.5;
    const head = outlined(new THREE.SphereGeometry(height * 0.16, 16, 12), toon(skin), 1.08);
    head.position.y = height * 0.9;
    const leg = outlined(new THREE.CapsuleGeometry(height * 0.08, height * 0.2, 3, 8), toon(legs), 1.1);
    leg.position.set(0, height * 0.18, 0);
    g.add(torso, head, leg);
    return g;
  };
  const yaseen = kid(6, 0x7b4f2e, 0xc4a267, 0xd8c8a0);
  const mira = kid(5.2, 0xa0714f, 0xf0c040, 0x7b5a3a);
  const ziad = kid(3, 0x5c3317, 0xffffff, 0xf08a24);
  yaseen.position.set(-8, 0, 60);
  mira.position.set(0, 0, 62);
  ziad.position.set(6, 0, 63);
  heroes.add(yaseen, mira, ziad);
  heroes.position.copy(sites.meroe);
  heroes.visible = body.dataset.scene === "heroes";
  scene.add(heroes);

  // Drifting dust.
  const dustCount = small ? 500 : 1400;
  const dust = new Float32Array(dustCount * 3);
  for (let i = 0; i < dustCount; i++) {
    dust[i * 3] = (Math.random() - 0.5) * 900;
    dust[i * 3 + 1] = Math.random() * 120;
    dust[i * 3 + 2] = 200 - Math.random() * 1200;
  }
  const dustGeo = new THREE.BufferGeometry();
  dustGeo.setAttribute("position", new THREE.BufferAttribute(dust, 3));
  const motes = new THREE.Points(dustGeo, new THREE.PointsMaterial({ color: 0xf5da92, size: 1.4, transparent: true, opacity: 0.5, depthWrite: false }));
  scene.add(motes);

  // Routes: camera position, the point it looks at, and the sky, keyed along the scroll.
  const v = (x, y, z) => new THREE.Vector3(x, y, z);
  const K = sites.kerma;
  const N = sites.napata;
  const M = sites.meroe;
  const dusk = 0x1b120a;
  const gold = 0x6b3c14;
  const sunset = 0x5a2a12;
  const dawn = 0x2a1c12;
  const routes = {
    journey: [
      { p: v(140, 120, 220), l: K, sky: dawn },
      { p: v(70, 34, 80), l: K, sky: gold },
      { p: v(220, 70, -170), l: N, sky: gold },
      { p: v(160, 26, -230), l: v(N.x, 30, N.z), sky: sunset },
      { p: v(60, 60, -560), l: M, sky: sunset },
      { p: v(10, 22, -620), l: v(M.x, 8, M.z), sky: dusk },
      { p: v(-30, 220, -480), l: M, sky: dusk }
    ],
    kerma: [
      { p: v(160, 110, 200), l: K, sky: dawn },
      { p: v(80, 26, 70), l: v(0, 8, 0), sky: gold },
      { p: v(-60, 18, 70), l: v(0, 10, 0), sky: gold },
      { p: v(-90, 40, -60), l: K, sky: sunset },
      { p: v(40, 160, -120), l: K, sky: dusk }
    ],
    napata: [
      { p: v(N.x + 260, 110, N.z + 260), l: N, sky: dawn },
      { p: v(N.x - 20, 24, N.z + 150), l: v(N.x, 34, N.z), sky: gold },
      { p: v(N.x - 140, 18, N.z + 120), l: v(N.x - 120, 6, N.z + 60), sky: gold },
      { p: v(N.x + 160, 40, N.z + 60), l: v(N.x + 66, 50, N.z + 8), sky: sunset },
      { p: v(N.x + 60, 200, N.z + 180), l: N, sky: dusk }
    ],
    meroe: [
      { p: v(M.x + 220, 120, M.z + 220), l: M, sky: dawn },
      { p: v(M.x + 60, 20, M.z + 90), l: v(M.x, 8, M.z), sky: sunset },
      { p: v(M.x - 100, 16, M.z + 40), l: v(M.x, 8, M.z), sky: sunset },
      { p: v(M.x - 40, 30, M.z - 110), l: M, sky: dusk },
      { p: v(M.x, 230, M.z + 140), l: M, sky: dusk }
    ],
    heroes: [
      { p: v(M.x + 20, 8, M.z + 92), l: v(M.x, 4, M.z + 60), sky: gold },
      { p: v(M.x - 30, 10, M.z + 84), l: v(M.x, 5, M.z + 60), sky: gold },
      { p: v(M.x + 80, 40, M.z + 120), l: v(M.x, 8, M.z + 20), sky: sunset },
      { p: v(M.x + 260, 70, M.z - 40), l: N, sky: sunset },
      { p: v(K.x + 160, 90, K.z + 160), l: K, sky: dusk }
    ]
  };
  const route = routes[body.dataset.scene] ?? routes.journey;
  const pathPos = new THREE.CatmullRomCurve3(route.map((k) => k.p), false, "centripetal");
  const pathLook = new THREE.CatmullRomCurve3(route.map((k) => k.l.clone()), false, "centripetal");
  const skies = route.map((k) => new THREE.Color(k.sky));
  const sky = new THREE.Color();

  let target = 0;
  let progress = 0;
  const pointer = { x: 0, y: 0, tx: 0, ty: 0 };

  const readScroll = () => {
    const max = document.documentElement.scrollHeight - innerHeight;
    target = max > 0 ? Math.min(1, Math.max(0, scrollY / max)) : 0;
  };
  addEventListener("scroll", readScroll, { passive: true });
  addEventListener("pointermove", (e) => {
    pointer.tx = (e.clientX / innerWidth - 0.5) * 2;
    pointer.ty = (e.clientY / innerHeight - 0.5) * 2;
  });
  addEventListener("resize", () => {
    camera.aspect = innerWidth / innerHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(innerWidth, innerHeight, false);
  });
  renderer.setSize(innerWidth, innerHeight, false);
  readScroll();
  progress = target;

  const look = new THREE.Vector3();
  const clock = new THREE.Clock();
  let running = true;
  document.addEventListener("visibilitychange", () => {
    running = !document.hidden;
    if (running) {
      clock.getDelta();
      requestAnimationFrame(frame);
    }
  });

  function frame() {
    if (!running) return;
    const dt = Math.min(clock.getDelta(), 0.05);
    const time = clock.elapsedTime;
    progress += (target - progress) * Math.min(1, dt * 3.2);
    pointer.x += (pointer.tx - pointer.x) * Math.min(1, dt * 2.5);
    pointer.y += (pointer.ty - pointer.y) * Math.min(1, dt * 2.5);

    const t = THREE.MathUtils.clamp(progress, 0, 0.9999);
    pathPos.getPoint(t, camera.position);
    pathLook.getPoint(t, look);
    camera.position.x += pointer.x * 8;
    camera.position.y += -pointer.y * 4 + Math.sin(time * 0.4) * 0.6;
    camera.lookAt(look);

    const seg = t * (skies.length - 1);
    const i = Math.floor(seg);
    sky.copy(skies[i]).lerp(skies[Math.min(i + 1, skies.length - 1)], seg - i);
    scene.background = sky;
    scene.fog.color.copy(sky);
    sun.intensity = 2.6 - t * 0.9;
    sun.color.setHSL(0.09 - t * 0.04, 0.8, 0.68);

    motes.rotation.y = time * 0.005;
    if (heroes.visible) {
      yaseen.position.y = Math.abs(Math.sin(time * 2.2)) * 0.5;
      ziad.position.y = Math.abs(Math.sin(time * 3.4 + 1)) * 0.6;
      mira.rotation.y = Math.sin(time * 0.7) * 0.3;
    }
    renderer.render(scene, camera);
    requestAnimationFrame(frame);
  }

  body.classList.add("has-3d");
  requestAnimationFrame(frame);
}
