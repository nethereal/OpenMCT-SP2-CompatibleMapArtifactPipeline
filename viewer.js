import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

const TILES = [
    'SPN_0_0', 'SPN_0_1', 'SPN_0_2', 'SPN_0_3', 'SPN_0_4', 'SPN_0_5',
    'SPN_1_0', 'SPN_1_1', 'SPN_1_2', 'SPN_1_3', 'SPN_1_4', 'SPN_1_5',
];

let camera, scene, renderer, controls;
let loadedCount = 0;

init();
render();

function init() {
    scene = new THREE.Scene();
    scene.background = new THREE.Color(0x87ceeb);

    camera = new THREE.PerspectiveCamera(60, window.innerWidth / window.innerHeight, 10, 500000);
    camera.position.set(30000, 20000, 30000);

    renderer = new THREE.WebGLRenderer({ antialias: true });
    renderer.setPixelRatio(window.devicePixelRatio);
    renderer.setSize(window.innerWidth, window.innerHeight);
    renderer.shadowMap.enabled = true;
    document.body.appendChild(renderer.domElement);

    controls = new OrbitControls(camera, renderer.domElement);
    controls.target.set(0, 500, 0);

    scene.add(new THREE.AmbientLight(0xffffff, 0.6));
    const dirLight = new THREE.DirectionalLight(0xffffff, 1.2);
    dirLight.position.set(10000, 20000, 10000);
    dirLight.castShadow = true;
    scene.add(dirLight);

    const sea = new THREE.Mesh(
        new THREE.PlaneGeometry(200000, 200000),
        new THREE.MeshPhongMaterial({ color: 0x004488, transparent: true, opacity: 0.6, side: THREE.DoubleSide })
    );
    sea.rotation.x = -Math.PI / 2;
    sea.position.y = 600;
    scene.add(sea);

    scene.add(new THREE.GridHelper(100000, 20, 0xffffff, 0x444444));

    const loader = new GLTFLoader();
    TILES.forEach(name => {
        loader.load(`./Tileset/${name}.glb`, (gltf) => {
            loadedCount++;
            console.log(`Loaded [${loadedCount}/12]: ${name}`);
            gltf.scene.traverse(c => {
                if (c.isMesh) {
                    c.material = new THREE.MeshStandardMaterial({
                        vertexColors: true,
                        roughness: 0.8,
                        metalness: 0.1,
                        side: THREE.DoubleSide
                    });
                    c.castShadow = true;
                    c.receiveShadow = true;
                    c.frustumCulled = false;
                }
            });
            scene.add(gltf.scene);
            if (loadedCount === TILES.length) centerCamera();
        }, undefined, (err) => console.error(`Error loading ${name}:`, err));
    });

    window.addEventListener('resize', onWindowResize);
}

function centerCamera() {
    const box = new THREE.Box3().setFromObject(scene);
    const center = new THREE.Vector3();
    box.getCenter(center);
    controls.target.copy(center);
    controls.update();
}

function onWindowResize() {
    camera.aspect = window.innerWidth / window.innerHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(window.innerWidth, window.innerHeight);
}

function render() {
    requestAnimationFrame(render);
    controls.update();
    renderer.render(scene, camera);
}
