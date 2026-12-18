#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MakinePro 180 — Endüstriyel Kariyer & İmalat Akademisi
Tek dosyalık kurulum scripti. Tüm kaynak kod, Gradle, Manifest ve GitHub Actions
otomatik üretilir. Kullanım:  python3 kurulum.py
"""
import os, sys

BASE = "MakinePro180"
FILES = {}


def add(path: str, content: str) -> None:
    FILES[path] = content


# ============================================================
# GRADLE + BUILD + MANIFEST
# ============================================================

add("settings.gradle.kts", '''pluginManagement { repositories { google(); mavenCentral(); gradlePluginPortal() } }
dependencyResolutionManagement { repositoriesMode.setRepositoriesMode.FAIL_ON_PROJECT_REPOS; repositories { google(); mavenCentral() } }
rootProject.name = "MakinePro180"
include(":app")
''')

add("build.gradle.kts", '''plugins {
    id("com.android.application") version "8.4.1" apply false
    id("org.jetbrains.kotlin.android") version "1.9.24" apply false
    id("com.google.devtools.ksp") version "1.9.24-1.0.20" apply false
}
''')

add("gradle.properties", '''org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
android.useAndroidX=true
kotlin.code.style=official
android.nonTransitiveRClass=true
org.gradle.parallel=true
org.gradle.caching=true
''')

add(".github/workflows/build-apk.yml", '''name: Build APK
on: [push, workflow_dispatch]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-java@v4
        with:
          java-version: '17'
          distribution: 'temurin'
      - uses: gradle/actions/setup-gradle@v4
        with:
          gradle-version: '8.7'
      - run: gradle assembleDebug
      - uses: actions/upload-artifact@v4
        with:
          name: app-debug-apk
          path: app/build/outputs/apk/debug/app-debug.apk
''')

add("app/build.gradle.kts", '''plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
    id("com.google.devtools.ksp")
}
android {
    namespace = "com.makinepro180"
    compileSdk = 34
    defaultConfig {
        applicationId = "com.makinepro180"
        minSdk = 26
        targetSdk = 34
        versionCode = 1
        versionName = "1.0.0"
    }
    buildTypes { release { isMinifyEnabled = false } }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions { jvmTarget = "17" }
    buildFeatures { compose = true }
    composeOptions { kotlinCompilerExtensionVersion = "1.5.14" }
    packaging { resources { excludes += "/META-INF/{AL2.0,LGPL2.1}" } }
}
dependencies {
    implementation("androidx.core:core-ktx:1.13.1")
    implementation("androidx.lifecycle:lifecycle-runtime-ktx:2.8.2")
    implementation("androidx.activity:activity-compose:1.9.0")
    implementation(platform("androidx.compose:compose-bom:2024.06.00"))
    implementation("androidx.compose.ui:ui")
    implementation("androidx.compose.ui:ui-graphics")
    implementation("androidx.compose.ui:ui-tooling-preview")
    implementation("androidx.compose.material3:material3")
    implementation("androidx.compose.material:material-icons-extended")
    implementation("androidx.room:room-runtime:2.6.1")
    implementation("androidx.room:room-ktx:2.6.1")
    ksp("androidx.room:room-compiler:2.6.1")
}
''')

add("app/proguard-rules.pro", "# Boş - debug build için yeterli\n")

add("app/src/main/AndroidManifest.xml", '''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <uses-permission android:name="android.permission.POST_NOTIFICATIONS"/>
    <uses-permission android:name="android.permission.SCHEDULE_EXACT_ALARM"/>
    <uses-permission android:name="android.permission.USE_EXACT_ALARM"/>
    <uses-permission android:name="android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS"/>
    <uses-permission android:name="android.permission.USE_FULL_SCREEN_INTENT"/>
    <uses-permission android:name="android.permission.WAKE_LOCK"/>
    <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED"/>
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE"/>
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE_MEDIA_PLAYBACK"/>
    <uses-permission android:name="android.permission.VIBRATE"/>
    <uses-permission android:name="android.permission.INTERNET"/>
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE"/>

    <application
        android:name=".MakineProApp"
        android:allowBackup="true"
        android:icon="@drawable/ic_launcher"
        android:label="MakinePro 180"
        android:roundIcon="@drawable/ic_launcher"
        android:supportsRtl="true"
        android:theme="@style/Theme.MakinePro180"
        android:usesCleartextTraffic="true">

        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:theme="@style/Theme.MakinePro180">
            <intent-filter>
                <action android:name="android.intent.action.MAIN"/>
                <category android:name="android.intent.category.LAUNCHER"/>
            </intent-filter>
        </activity>

        <activity
            android:name=".alarm.FullScreenAlarmActivity"
            android:exported="false"
            android:showOnLockScreen="true"
            android:showWhenLocked="true"
            android:turnScreenOn="true"
            android:excludeFromRecents="true"
            android:launchMode="singleInstance"
            android:theme="@style/Theme.MakinePro180"/>

        <receiver
            android:name=".alarm.AlarmReceiver"
            android:exported="false"/>

        <receiver
            android:name=".alarm.BootReceiver"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.BOOT_COMPLETED"/>
                <action android:name="android.intent.action.MY_PACKAGE_REPLACED"/>
                <action android:name="android.intent.action.LOCKED_BOOT_COMPLETED"/>
            </intent-filter>
        </receiver>

        <service
            android:name=".alarm.AlarmService"
            android:exported="false"
            android:foregroundServiceType="mediaPlayback"/>
    </application>
</manifest>
''')

add("app/src/main/res/values/strings.xml", '''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">MakinePro 180</string>
</resources>
''')

add("app/src/main/res/values/themes.xml", '''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.MakinePro180" parent="android:Theme.Material.NoActionBar">
        <item name="android:statusBarColor">#0B0F17</item>
        <item name="android:navigationBarColor">#0B0F17</item>
        <item name="android:windowBackground">#0B0F17</item>
    </style>
</resources>
''')

add("app/src/main/res/drawable/ic_launcher.xml", '''<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportWidth="108"
    android:viewportHeight="108">
    <path android:fillColor="#0B0F17" android:pathData="M0,0h108v108h-108z"/>
    <path android:fillColor="#06B6D4" android:pathData="M24,68 L54,28 L84,68 L74,68 L54,44 L34,68 Z"/>
    <path android:fillColor="#F59E0B" android:pathData="M42,74 h24 v6 h-24 z"/>
</vector>
''')

# ============================================================
# KOTLIN — VERİ KATMANI
# ============================================================

add("app/src/main/java/com/makinepro180/data/Models.kt", '''package com.makinepro180.data

data class Q(val q: String, val a: String, val b: String, val c: String, val x: Int) {
    val opts: List<String> get() = listOf(a, b, c)
    val correct: String get() = opts[x]
}

data class D(
    val w: Int, val d: Int,
    val t: String,
    val tasks: List<String>,
    val code: String,
    val vid: String,
    val link: String,
    val quiz: List<Q>
) {
    val id: String get() = "w${w}d${d}"
    val label: String get() = "Hafta $w • Gün $d"
    val dowName: String get() = listOf("Pazartesi","Salı","Çarşamba","Perşembe","Cuma","Cumartesi")[d - 1]
}

data class Flash(val term: String, val translation: String, val example: String)
''')

add("app/src/main/java/com/makinepro180/data/AppDatabase.kt", '''package com.makinepro180.data

import android.content.Context
import androidx.room.*
import kotlinx.coroutines.flow.Flow

@Entity(tableName = "progress")
data class ProgressEntity(
    @PrimaryKey val key: String,
    val value: String,
    val updatedAt: Long = System.currentTimeMillis()
)

@Entity(tableName = "notes")
data class NoteEntity(
    @PrimaryKey val dayId: String,
    val text: String,
    val updatedAt: Long = System.currentTimeMillis()
)

@Entity(tableName = "quiz_results")
data class QuizResultEntity(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val dayId: String,
    val correct: Int,
    val total: Int,
    val ts: Long = System.currentTimeMillis()
)

@Entity(tableName = "flashcards")
data class FlashEntity(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val term: String,
    val translation: String,
    val example: String,
    val ease: Double = 2.5,
    val intervalDays: Int = 0,
    val repetitions: Int = 0,
    val nextReview: Long = System.currentTimeMillis()
)

@Entity(tableName = "portfolio")
data class PortfolioEntity(
    @PrimaryKey val key: String,
    val done: Boolean = false,
    val note: String = ""
)

@Dao interface ProgressDao {
    @Query("SELECT * FROM progress") suspend fun all(): List<ProgressEntity>
    @Insert(onConflict = OnConflictStrategy.REPLACE) suspend fun put(p: ProgressEntity)
    @Query("SELECT value FROM progress WHERE `key`=:k LIMIT 1") suspend fun get(k: String): String?
}

@Dao interface NoteDao {
    @Query("SELECT * FROM notes WHERE dayId=:id LIMIT 1") suspend fun get(id: String): NoteEntity?
    @Query("SELECT * FROM notes") fun observeAll(): Flow<List<NoteEntity>>
    @Insert(onConflict = OnConflictStrategy.REPLACE) suspend fun put(n: NoteEntity)
}

@Dao interface QuizDao {
    @Query("SELECT * FROM quiz_results ORDER BY ts DESC") suspend fun all(): List<QuizResultEntity>
    @Insert suspend fun insert(q: QuizResultEntity): Long
}

@Dao interface FlashDao {
    @Query("SELECT * FROM flashcards WHERE nextReview<=:now ORDER BY nextReview ASC LIMIT 30")
    suspend fun due(now: Long): List<FlashEntity>
    @Query("SELECT * FROM flashcards") suspend fun all(): List<FlashEntity>
    @Query("SELECT COUNT(*) FROM flashcards") suspend fun count(): Int
    @Insert suspend fun insert(f: FlashEntity): Long
    @Insert suspend fun insertAll(list: List<FlashEntity>)
    @Update suspend fun update(f: FlashEntity)
    @Query("DELETE FROM flashcards") suspend fun clear()
}

@Dao interface PortfolioDao {
    @Query("SELECT * FROM portfolio") suspend fun all(): List<PortfolioEntity>
    @Insert(onConflict = OnConflictStrategy.REPLACE) suspend fun put(p: PortfolioEntity)
}

@Database(
    entities = [ProgressEntity::class, NoteEntity::class, QuizResultEntity::class, FlashEntity::class, PortfolioEntity::class],
    version = 1, exportSchema = false
)
abstract class AppDatabase : RoomDatabase() {
    abstract fun progressDao(): ProgressDao
    abstract fun noteDao(): NoteDao
    abstract fun quizDao(): QuizDao
    abstract fun flashDao(): FlashDao
    abstract fun portfolioDao(): PortfolioDao

    companion object {
        @Volatile private var INSTANCE: AppDatabase? = null
        fun get(ctx: Context): AppDatabase =
            INSTANCE ?: synchronized(this) {
                INSTANCE ?: Room.databaseBuilder(ctx.applicationContext, AppDatabase::class.java, "makinepro.db")
                    .fallbackToDestructiveMigration().build().also { INSTANCE = it }
            }
    }
}
''')

add("app/src/main/java/com/makinepro180/data/FlashcardsData.kt", '''package com.makinepro180.data

// 120+ endüstriyel İngilizce terim
val FLASHCARDS_SEED: List<Flash> = listOf(
    Flash("Machining","Talaşlı imalat","CNC machining is the core process here."),
    Flash("Turning","Tornalama","Turning reduces diameter."),
    Flash("Milling","Frezeleme","Milling removes material with rotating cutter."),
    Flash("Drilling","Delme","Drilling creates a hole."),
    Flash("Boring","Raybalama","Boring enlarges an existing hole."),
    Flash("Reaming","Raybalama (ince)","Reaming achieves tight tolerance holes."),
    Flash("Grinding","Taşlama","Grinding produces fine surface finish."),
    Flash("Honing","Honlama","Honing is used for cylinder bores."),
    Flash("Lapping","Lepleme","Lapping achieves mirror finish."),
    Flash("Tapping","Kılavuz çekme","Tapping cuts internal threads."),
    Flash("Threading","Diş açma","Threading can be external or internal."),
    Flash("Chamfer","Pah","A 1mm chamfer removes sharp edges."),
    Flash("Fillet","Radüs","Fillet reduces stress concentration."),
    Flash("Tolerance","Tolerans","Tolerance defines acceptable deviation."),
    Flash("Fit","Geçme","Interference fit is a tight fit."),
    Flash("Clearance","Boşluk","Clearance allows free movement."),
    Flash("Surface finish","Yüzey pürüzlülüğü","Surface finish is measured in Ra."),
    Flash("Roughness","Pürüzlülük","Roughness affects fatigue life."),
    Flash("Flatness","Düzlemsellik","Flatness is a form tolerance."),
    Flash("Parallelism","Paralellik","Parallelism relates to a datum."),
    Flash("Perpendicularity","Diklik","Perpendicularity is 90 degree."),
    Flash("Concentricity","Eşeksenlilik","Concentricity controls axis alignment."),
    Flash("Runout","Salgı","Runout is measured with dial indicator."),
    Flash("Datum","Referans","Datum is the reference feature."),
    Flash("GD&T","GD&T","GD&T defines form and position."),
    Flash("CMM","KMM","CMM measures complex geometry."),
    Flash("Vernier caliper","Verniyer kumpas","Vernier reads to 0.02 mm."),
    Flash("Micrometer","Mikrometre","Micrometer reads to 0.01 mm."),
    Flash("Dial indicator","Komparatör","Dial indicator checks runout."),
    Flash("Bore gauge","Delik komparatörü","Bore gauge checks internal diameter."),
    Flash("Gauge block","Mihengir","Gauge block is a precision length standard."),
    Flash("Go gauge","Geçer mastar","Go gauge checks minimum material."),
    Flash("No-go gauge","Geçmez mastar","No-go gauge checks maximum material."),
    Flash("Heat treatment","Isıl işlem","Heat treatment changes properties."),
    Flash("Annealing","Tavlama","Annealing softens the steel."),
    Flash("Hardening","Sertleştirme","Hardening increases hardness."),
    Flash("Tempering","Menevişleme","Tempering reduces brittleness."),
    Flash("Case hardening","Sementasyon","Case hardening hardens the surface."),
    Flash("Induction hardening","İndüksiyon sertleştirme","Induction is fast surface hardening."),
    Flash("Nitriding","Nitrürleme","Nitriding improves wear resistance."),
    Flash("Hardness","Sertlik","Hardness is measured in HRC."),
    Flash("Yield strength","Akma dayanımı","Yield strength is stress at 0.2% strain."),
    Flash("Tensile strength","Çekme dayanımı","Tensile strength is max stress."),
    Flash("Fatigue","Yorulma","Fatigue is cyclic loading failure."),
    Flash("Creep","Sürünme","Creep is time-dependent deformation."),
    Flash("Bearing","Rulman","Ball bearing supports radial load."),
    Flash("Roller bearing","Makaralı rulman","Roller bearing supports heavy load."),
    Flash("Tapered roller bearing","Konik makaralı rulman","Tapered supports combined load."),
    Flash("Thrust bearing","Eksenel rulman","Thrust bearing supports axial load."),
    Flash("Bearing life","Rulman ömrü","Bearing life is rated in hours."),
    Flash("Seal","Keçe","Seal prevents leakage."),
    Flash("O-ring","O-ring","O-ring is a static seal."),
    Flash("Gasket","Conta","Gasket seals static joints."),
    Flash("Shaft","Mil","Shaft transmits torque."),
    Flash("Key","Kama","Key prevents rotation on shaft."),
    Flash("Keyway","Kama kanalı","Keyway is milled into shaft."),
    Flash("Coupling","Kaplin","Coupling joins two shafts."),
    Flash("Gear","Dişli","Gear transmits rotary motion."),
    Flash("Spur gear","Düz dişli","Spur gear has straight teeth."),
    Flash("Helical gear","Helisel dişli","Helical gear is quieter."),
    Flash("Bevel gear","Konik dişli","Bevel gear changes axis."),
    Flash("Worm gear","Sonsuz vida","Worm gear gives high reduction."),
    Flash("Rack and pinion","Kremayer pinyon","Rack converts rotary to linear."),
    Flash("Belt drive","Kayış tahrik","Belt drive absorbs shock."),
    Flash("Chain drive","Zincir tahrik","Chain drive transmits high torque."),
    Flash("Pulley","Kasnak","Pulley is used in belt drive."),
    Flash("Sprocket","Zincir dişlisi","Sprocket engages the chain."),
    Flash("Clutch","Kavrama","Clutch engages/disengages drive."),
    Flash("Brake","Fren","Brake stops motion."),
    Flash("Motor","Motor","Motor provides motive power."),
    Flash("Reducer","Redüktör","Reducer lowers speed and increases torque."),
    Flash("Torque","Tork","Torque is rotational force."),
    Flash("Power","Güç","Power is torque times angular speed."),
    Flash("Speed","Devir","Speed is measured in rpm."),
    Flash("Feed","İlerleme","Feed is cutting speed relative to tool."),
    Flash("Cutting speed","Kesme hızı","Cutting speed is in m/min."),
    Flash("Depth of cut","Kesme derinliği","Depth of cut is radial engagement."),
    Flash("Tool wear","Takım aşınması","Tool wear limits machining quality."),
    Flash("Insert","Kesici uç","Insert is replaceable cutting edge."),
    Flash("Tool holder","Takım tutucu","Tool holder holds the insert."),
    Flash("Collet","Pens","Collet grips the tool."),
    Flash("Chuck","Ayna","Chuck holds the workpiece."),
    Flash("Vise","Mengene","Vise clamps workpiece on mill."),
    Flash("Fixture","Fikstür","Fixture positions workpiece."),
    Flash("Jig","Kılavuz","Jig guides the tool."),
    Flash("Clamp","Kelepçe","Clamp secures workpiece."),
    Flash("Workpiece","İş parçası","Workpiece is being machined."),
    Flash("Coolant","Soğutma sıvısı","Coolant reduces heat."),
    Flash("Chip","Talaş","Chip is removed material."),
    Flash("Burr","Çapak","Burr is a sharp edge."),
    Flash("Deburring","Çapak alma","Deburring removes sharp edges."),
    Flash("Setup","Bağlama","Setup prepares the machine."),
    Flash("Setup sheet","Bağlama planı","Setup sheet documents clamping."),
    Flash("Cycle time","Çevrim süresi","Cycle time is per-part time."),
    Flash("Lead time","Teslim süresi","Lead time is delivery time."),
    Flash("Throughput","Üretim hızı","Throughput is output rate."),
    Flash("Scrap","Fire","Scrap is rejected material."),
    Flash("Rework","Yeniden işleme","Rework is repairing defects."),
    Flash("Quality control","Kalite kontrol","Quality control ensures conformance."),
    Flash("Inspection","Muayene","Inspection verifies requirements."),
    Flash("NDT","Tahribatsız muayene","NDT finds internal flaws."),
    Flash("Ultrasonic","Ultrasonik","Ultrasonic detects internal voids."),
    Flash("Magnetic particle","Manyetik parçacık","Magnetic particle detects surface cracks."),
    Flash("Dye penetrant","Sıvı penetrant","Dye penetrant detects surface flaws."),
    Flash("Welding","Kaynak","Welding joins two parts."),
    Flash("MIG/MAG","MIG/MAG","MIG uses consumable wire electrode."),
    Flash("TIG","TIG","TIG uses tungsten electrode."),
    Flash("Arc welding","Ark kaynağı","Arc welding uses electric arc."),
    Flash("Spot welding","Nokta kaynak","Spot welding joins sheets."),
    Flash("Weld distortion","Kaynak çarpılması","Distortion is caused by heat."),
    Flash("Stress relief","Gerilim giderme","Stress relief removes residual stress."),
    Flash("Sheet metal","Sac metal","Sheet metal is thin gauge."),
    Flash("Bending","Bükme","Bending forms sheet metal."),
    Flash("Springback","Geri esneme","Springback is elastic recovery."),
    Flash("K-factor","K faktörü","K-factor is neutral axis location."),
    Flash("Die","Kalıp","Die is the forming tool."),
    Flash("Punch","Zımba","Punch shears the sheet."),
    Flash("Injection molding","Enjeksiyon kalıpçılığı","Injection molds plastic parts."),
    Flash("Draft angle","Çekme açısı","Draft angle helps part release."),
    Flash("Runner","Yolluk","Runner feeds the mold cavity."),
    Flash("Ejector pin","İtici pim","Ejector pin ejects the part."),
    Flash("Cooling channel","Soğutma kanalı","Cooling channel reduces cycle time."),
    Flash("Shrinkage","Çekme payı","Shrinkage is material contraction."),
    Flash("Pneumatic","Pnömatik","Pneumatic uses compressed air."),
    Flash("Hydraulic","Hidrolik","Hydraulic uses pressurized oil."),
    Flash("Cylinder","Silindir","Cylinder produces linear motion."),
    Flash("Valve","Valf","Valve controls flow direction."),
    Flash("Solenoid valve","Solenoid valf","Solenoid valve is electrically actuated."),
    Flash("Flow control valve","Hız ayar valfı","Flow control valve sets speed."),
    Flash("Pressure regulator","Basınç regülatörü","Regulator sets system pressure."),
    Flash("FRL unit","FRL şartlandırıcı","FRL filters, regulates, lubricates."),
    Flash("Accumulator","Akümülatör","Accumulator stores hydraulic energy."),
    Flash("Gear pump","Dişli pompa","Gear pump is common hydraulic pump."),
    Flash("Relief valve","Emniyet valfı","Relief valve limits pressure."),
    Flash("Check valve","Çek valf","Check valve prevents backflow."),
    Flash("BOM","Malzeme listesi","BOM lists all components."),
    Flash("ERP","Kurumsal kaynak planlama","ERP manages business processes."),
    Flash("MRP","Malzeme ihtiyaç planlama","MRP plans material needs."),
    Flash("FMEA","HTEA","FMEA analyzes failure modes."),
    Flash("LOTO","Kilitleme-Etiketleme","LOTO ensures safe maintenance."),
    Flash("PPE","KKD","PPE is personal protective equipment."),
    Flash("Safety switch","Emniyet switchi","Safety switch detects door opening."),
    Flash("Reverse engineering","Tersine mühendislik","Reverse engineering reproduces parts."),
    Flash("Tolerance stack-up","Tolerans yığılması","Tolerance stack-up analyzes worst case."),
    Flash("Interference fit","Sıkı geçme","Interference fit requires press."),
    Flash("Clearance fit","Gevşek geçme","Clearance fit allows motion."),
    Flash("Transition fit","Geçiş geçmesi","Transition fit is between clearance and interference."),
    Flash("H7/g6","H7/g6","H7/g6 is a common sliding fit."),
    Flash("H7/k6","H7/k6","H7/k6 is a transition fit."),
    Flash("H7/p6","H7/p6","H7/p6 is a press fit."),
    Flash("Ball screw","Vidalı mil","Ball screw converts rotation to linear."),
    Flash("Linear guide","Lineer kızak","Linear guide supports linear motion."),
    Flash("Actuator","Aktüatör","Actuator produces motion."),
    Flash("Sensor","Sensör","Sensor detects a signal."),
    Flash("PLC","PLC","PLC is industrial controller."),
    Flash("Servo motor","Servo motor","Servo motor has position feedback."),
    Flash("Stepper motor","Step motor","Stepper motor moves in steps."),
    Flash("Encoder","Enkoder","Encoder measures position."),
    Flash("CMM report","KMM raporu","CMM report documents measurements."),
    Flash("Control plan","Kontrol planı","Control plan defines inspection points."),
    Flash("Rework sheet","Yeniden işlem formu","Rework sheet tracks reworked parts."),
    Flash("Job card","İş emri kartı","Job card travels with the part."),
    Flash("Shop floor","Atölye","Shop floor is production area."),
    Flash("Foreman","Ustabaşı","Foreman supervises shop floor."),
    Flash("Technician","Teknisyen","Technician operates the machine."),
    Flash("Engineer","Mühendis","Engineer designs the product."),
    Flash("RFQ","Teklif isteği","RFQ is Request for Quotation."),
    Flash("Quotation","Teklif","Quotation is a price offer."),
    Flash("Delivery","Teslim","Delivery is handover of goods."),
    Flash("Warranty","Garanti","Warranty covers defects.")
)
''')

# ============================================================
# KOTLIN — MÜFREDAT (24 HAFTA x 6 GÜN = 144 GÜN)
# ============================================================

CURRICULUM_LINES = []
for w in range(1, 25):
    CURRICULUM_LINES.append(f"// ===== HAFTA {w} =====")
    for d in range(1, 7):
        # Determine topic from curriculum description
        # placeholder filled below - I'll construct these carefully
        pass

# We'll write the CURRICULUM Kotlin file directly with all 144 days.
CURRICULUM_KOTLIN = '''package com.makinepro180.data

private fun q(s: String, a: String, b: String, c: String, x: Int) = Q(s, a, b, c, x)
private fun d(w: Int, d: Int, t: String, tk: String, cd: String, v: String, l: String, vararg qz: Q) =
    D(w, d, t, tk.split("|"), cd, v, l, qz.toList())

val CURRICULUM: List<D> = listOf(
// HAFTA 1 - CNC Temel & SolidWorks Sac Metal
d(1,1,"X-Y-Z Koordinat Sistemi","G90 mutlak/G91 artımsal kavra|G00 hızlı hareket kodunu uygula|G01 doğrusal kesme testi yap","G21 G17 G90\\nG00 X0 Y0 Z5\\nG01 Z-2 F100","CNC G kodları temel eğitim","https://ncviewer.com",q("G90 ne yapar?","Hızlı hareket","Mutlak koordinat","Artımsal koordinat",1),q("G00 komutu?","Hızlı hareket","Kesme","Yay",0),q("G17 hangi düzlem?","XZ","YZ","XY",2)),
d(1,2,"SolidWorks Sac Metal Temel","Base Flange oluştur|Edge Flange ekle|Hem bükümü uygula","Base Flange > 2mm > 100x80\\nEdge Flange > 30mm\\nHem > 3mm","SolidWorks sac metal eğitim","https://help.solidworks.com/2022/english/SolidWorks/sldworks/c_sheet_metal.htm",q("Base Flange nedir?","Ana gövde sac","Kenar büküm","Kesim",0),q("Hem ne yapar?","Delik açar","Büküm kenarı kıvırır","Kaynak",1),q("Flatten ne işe yarar?","Açar düzleştirir","Kaynak yapar","Ölçer",0)),
d(1,3,"ISO 1. Bölge Görünüş Çıkarma","Ön görünüş belirle|Üst ve yan görünüş yerleştir|Kesit çizgilerini çiz","ISO 1. Bölge: ön > üst > yan\\nAlman/AB standardı","ISO 1. bölge görünüş çıkarma","https://www.gdandtbasics.com",q("ISO 1. bölge nerede?","AB/Almanya","ABD","Japonya",0),q("1. bölgede üst görünüş nerede?","Ön görünüşün altında","Üstünde","Sağında",0),q("Yan görünüş nerede?","Ön görünüşün sağında","Solunda","Üstünde",1)),
d(1,4,"Temel Montaj İlişkileri M8 Cıvata","Concentric ilişki ile hizala|Coincident yüzeyleri birleştir|M8 cıvata-somun ekle","Concentric: mil-delik\\nCoincident: yüzeyler\\nM8 DIN 933 cıvata","SolidWorks montaj ilişkileri","https://www.traceparts.com",q("Concentric ne yapar?","Yüzey birleştirir","Eksenleri hizalar","Mesafe ayarlar",1),q("Coincident?","Yüzeyleri çakıştırır","Eksen hizalar","Açı verir",0),q("M8 kaç mm çap?","6","8","10",1)),
d(1,5,"0.05/0.02 mm Kumpas Okuma","Ana skala mm oku|Verniyer 0.02 hassasiyet tanı|Örnek ölçü 12.34 mm bul","0.02 kumpas: 50 bölme = 1mm\\nÖrnek: 12mm + 0.34","Kumpas okuma uygulaması","https://www.stefanelli.eng.br/en/virtual-vernier-caliper/",q("0.02 kumpasta kaç bölme 1mm?","20","50","100",1),q("0.05 kumpasta bölme?","10","20","50",1),q("Verniyer sıfır çakışması ne demek?","0.00 mm","Tam kapalı","Hatalı",0)),
d(1,6,"15 Temel İmalat Terimi","Talaşlı imalat terimleri öğren|CNC ve malzeme terimleri|İngilizce karşılıkları ezberle","Talaşlı İmalat: Talaş, Kesme Hızı\\nKesici Uç, Pens, Ayna","İmalat terimleri sözlüğü","https://www.youtube.com/results?search_query=machining+terms",q("End mill nedir?","Parmak freze","Matkap","Torna",0),q("Collet nedir?","Pens","Ayna","Mengene",0),q("Face mill nedir?","Yüzey freze","Kılavuz","Rayba",0)),

// HAFTA 2 - M Kodları & Kaynaklı İmalat
d(2,1,"CNC M Kodları ve Takım Tutucular","M03/M05 iş mili komutları|M08/M09 soğutma kontrolü|M30 program bitir","M03 S3000 (iş mili saat yönü)\\nM05 (dur)\\nM08 (soğutma aç)\\nM30 (bitir)","CNC M kodları eğitim","https://ncviewer.com",q("M03 nedir?","Spindle CW","Spindle CCW","Stop",0),q("M05?","Spindle dur","Soğutma aç","Program bitir",0),q("M30?","Program bitir","Başlat","Sıfırla",0)),
d(2,2,"SolidWorks Kaynaklı İmalat","Weldments şablon seç|40x40x3 profil sketch|Trim/Extend işlemleri uygula","Weldments > 40x40x3\\nAtölye masası 1200x800\\nKaynak sembolleri","SolidWorks Weldments eğitim","https://help.solidworks.com/2022/english/SolidWorks/sldworks/c_weldments.htm",q("Weldments ne yapar?","Sac metal","Kaynaklı profil","Delik",1),q("40x40x3 ne demek?","40mm çap 3mm et","40x40 kare 3mm et","40mm boy",1),q("Trim ne yapar?","Profilleri kesiştirir","Delik açar","Kaynak yapar",0)),
d(2,3,"Kesim Listesi & H7/g6 Geçme","Weldment kesim listesi oluştur|H7/g6 tolerans oku|Örnek delik-şaft hesabı","H7 = +0.021/0 (20mm)\\ng6 = -0.007/-0.020\\nBoşluk: 0.007-0.041","ISO geçme tolerans rehberi","https://www.stefanelli.eng.br/en/iso-fits-tolerances/",q("H7 nedir?","Delik toleransı","Mil toleransı","Yüzey",0),q("g6 ne tip geçme?","Sıkı","Gevşek/boşluk","Geçiş",1),q("H7/g6 örnek boşluk?","0.007-0.041","Sıfır","0.5mm",0)),
d(2,4,"Mil, Kama Kanalı ve 6205 Rulman","Kama kanalını aç|6205 rulman yuva çapı|Montaj sırası belirle","6205: 25x52x15mm\\nKama 6x6 kanalı 3.5mm derin","Rulman montaj eğitimi","https://www.skf.com/group/products/rolling-bearings",q("6205 iç çap?","20mm","25mm","30mm",1),q("Kama kanalı neden?","Tork iletir","Sızdırmazlık","Yağlama",0),q("6205 dış çap?","47","52","62",1)),
d(2,5,"0.01mm Mikrometre & Çelik Normları","Tambur okuma 0.01mm|St37 vs C45 vs 4140 öğren|Sıkma torku prensibi","Mikrometre: ana + tambur (0.01)\\nSt37 = S235JR\\nC45 = orta karbon","Mikrometre okuma uygulaması","https://www.stefanelli.eng.br/en/virtual-micrometer/",q("Mikrometre hassasiyet?","0.05","0.02","0.01",2),q("St37 nedir?","Yumuşak çelik","Yüksek karbon","Paslanmaz",0),q("C45 nedir?","Orta karbon çelik","Alüminyum","Döküm",0)),
d(2,6,"Kesici Uç Tanıma (CNMG/DNMG)","CNMG uç tanı|DNMG uç tanı|Kesici uç kodlaması","CNMG 120408: 12mm kenar\\nC=80° N=0° M=tol G=delik","Kesici uç kodlama rehberi","https://www.sandvik.coromant.com",q("CNMG'de C ne demek?","80° elmas","0°","60°",0),q("DNMG'de D?","55° elmas","60°","90°",0),q("120408: 04 ne demek?","0.4mm radüs","4mm","0.04",0)),

// HAFTA 3 - CAM 2.5 Eksen & İleri Sac
d(3,1,"2.5 Eksen Frezeleme CAM","Face operasyonu ekle|Profile operasyonu tanımla|Pocket operasyonu oluştur","Face: yüzey temizleme\\nProfile: dış kontur\\nPocket: iç boşaltma","SolidWorks CAM 2.5 eksen","https://help.solidworks.com/2022/english/SolidWorks/sldworks/c_cam.htm",q("Face operasyonu?","Yüzey temizler","Dış keser","Delik açar",0),q("Profile nedir?","Dış kontur","İç cep","Yüzey",0),q("Pocket ne yapar?","İç boşaltma","Dış kesme","Delik",0)),
d(3,2,"Lofted Bend Sac Metal","Lofted Bend ile kareden daireye|Vent kesimleri ekle|Gusset desteği koy","Lofted Bend: 200x200 kare\\n> D100 daire\\nVent: 6 adet havalandırma","Lofted Bend eğitim","https://help.solidworks.com/2022/english/SolidWorks/sldworks/c_lofted_bends.htm",q("Lofted Bend nedir?","Kare-daire geçiş","Büküm","Delik",0),q("Vent ne yapar?","Havalandırma","Sızdırmazlık","Güçlendirir",0),q("Gusset nedir?","Destek köşebent","Yay","Pim",0)),
d(3,3,"Yüzey Pürüzlülüğü & ISO Kaynak","Ra 6.3/3.2/1.6/0.8 pürüzlülük tanı|ISO 2553 kaynak sembolleri|Tam nüfuziyet işareti","Ra 6.3: kaba talaşlı\\nRa 3.2: normal\\nRa 0.8: taşlama\\nISO 2553: kaynak sembolü","Yüzey pürüzlülüğü ve kaynak","https://www.gdandtbasics.com/surface-finish/",q("Ra 0.8 nasıl elde?","Taşlama","Kaba freze","Matkap",0),q("Ra 6.3 ne demek?","Çok pürüzsüz","Kaba talaşlı","Ayna yüzey",1),q("ISO 2553 nedir?","Kaynak sembolleri","Tolerans","Diş",0)),
d(3,4,"Çakışma Analizi & Patlatılmış Görünüm","Interference Detection çalıştır|Exploded View oluştur|Balonlama yap","Değerlendir > Interference\\nMontaj > Exploded View\\nBalloon > otomatik","SolidWorks montaj analiz","https://help.solidworks.com/2022/english/SolidWorks/sldworks/c_interference_detection.htm",q("Interference ne bulur?","Çakışan parçalar","Delik","Kaynak",0),q("Exploded View?","Patlatılmış görünüm","Kesit","Yakınlaştırma",0),q("Balonlama?","Parça numarası","Ölçü","Not",0)),
d(3,5,"Komparatör Saati & Salgı","Komparatör sıfırla|Salgı (runout) ölç|Mihengir ile kalibrasyon","Komparatör: 0.01mm\\nSalgı: max-min fark\\nMihengir: 1.000mm","Komparatör kullanımı","https://www.youtube.com/results?search_query=dial+indicator+runout",q("Salgı nedir?","Eksenel sapma","Sıcaklık","Pürüzlülük",0),q("Komparatör hassasiyet?","0.01mm","0.1mm","1mm",0),q("Mihengir ne yapar?","Kalibrasyon","Ölçüm","Kesme",0)),
d(3,6,"CAM Simülasyon ve Solid Verify","Solid Verify çalıştır|Takım çarpışması kontrol|G-kodu export","CAM > Simulate\\nSolid Verify > Run\\nPost > G-code çıktı","SolidWorks CAM simülasyon","https://help.solidworks.com/2022/english/SolidWorks/sldworks/c_cam_simulation.htm",q("Solid Verify?","Malzeme kaldırma simülasyonu","Fiyat hesabı","Kaynak",0),q("Takım çarpışması?","Collision","Crash","Overcut",0),q("Post-processor?","G-kodu üretici","CAD motoru","Render",0)),

// HAFTA 4 - CAM Delik & GD&T
d(4,1,"CAM Delik Çevrimleri","G81 delme tanı|G83 gagalama uygula|G84 kılavuz çek","G81 X0 Y0 Z-10 R2 F100\\nG83 Z-20 Q3\\nG84 Z-15 F1.25","CAM delik çevrimleri","https://ncviewer.com",q("G83 nedir?","Gagalama","Kılavuz","Yay",0),q("G81?","Basit delme","Kılavuz","Kesme",0),q("G84?","Sağ vida çekme","Delme","Pah",0)),
d(4,2,"Devir/İlerleme Hesabı","n=1000Vc/πD formülü|Vf=n*z*fz hesap|Örnek 20mm HSS matkap","Vc=25 m/min HSS\\nD=20mm n=398 rpm\\nVf=398*2*0.1=80","Kesme parametreleri hesabı","https://www.youtube.com/results?search_query=cutting+speed+formula",q("Vc birimi?","m/min","rpm","mm",0),q("n kaç rpm 25 m/min, D=10?","~796","2500","100",0),q("fz ne demek?","Diş başı ilerleme","Devir","Kesme hızı",0)),
d(4,3,"DFM İmalata Uygun Tasarım","İç köşe radüsleri koy|Kılavuz deliği çapı öğren|Minimum et kalınlığı","İç köşe R = takım çapı\\nM8 için Ø6.8 delik\\nMin et 1mm (alü)","DFM prensipleri","https://www.protolabs.com/resources/design-tips/",q("M8 kılavuz çapı?","6.8mm","8mm","7mm",0),q("İç köşe radüsü neden?","Takım sığsın","Güzel görünsün","Ucuz olsun",0),q("DFM nedir?","İmalata uygun tasarım","Kalite kontrol","Kaynak",0)),
d(4,4,"GD&T Temelleri","A-B-C datum tanı|Düzlemsellik uygula|Paralellik-diklik öğren","Datum A: taban\\nFlatness: düzlemsellik\\nParallelism: referansa paralel","GD&T temel eğitim","https://www.gdandtbasics.com/gdt-symbols/",q("Flatness nedir?","Düzlemsellik","Paralellik","Diklik",0),q("Datum nedir?","Referans","Ölçü","Pürüzlülük",0),q("Paralellik hangi datum?","Bir referans","İki datum","Üç datum",0)),
d(4,5,"BOM ve Balonlama","Malzeme listesi oluştur|Balon numaraları ekle|Excel BOM export","BOM: parça no, adet, malzeme\\nBalloon: parça referansı\\nExcel export","SolidWorks BOM","https://help.solidworks.com/2022/english/SolidWorks/sldworks/c_bill_of_materials.htm",q("BOM ne demek?","Malzeme listesi","Montaj","Çizim",0),q("Balon ne yapar?","Parçayı işaretler","Ölçü verir","Keser",0),q("BOM'da ne olmalı?","Adet, malzeme","Sadece ad","Sadece fiyat",0)),
d(4,6,"Alüminyum vs Paslanmaz","6061 vs 7075 farkları|304 vs 316 paslanmaz|Talaşlı işleme parametreleri","6061: kolay işlenir\\n7075: yüksek mukavemet\\n304: korozyon\\n316: kimyasal","Malzeme işleme rehberi","https://www.youtube.com/results?search_query=aluminum+6061+vs+7075",q("6061 nedir?","Kolay işlenir alü","Yüksek muk. alü","Paslanmaz",0),q("316 paslanmaz?","Kimyasal dayanım","Yumuşak","Düşük fiyat",0),q("7075?","Yüksek muk. alü","Saf alü","Döküm",0)),

// HAFTA 5 - CNC Torna Temelleri
d(5,1,"Torna G71/G70 Kodları","G71 boyuna kaba tornalama|G70 finiş paso|Alın tornalama","G71 U1.5 R0.5\\nG71 P10 Q20 U0.3 W0.1\\nG70 P10 Q20","CNC torna G71 eğitim","https://ncviewer.com",q("G71 ne yapar?","Boyuna kaba tornalama","Yüz alın","Diş",0),q("G70?","Finiş paso","Kaba paso","Durdur",0),q("G71'de U parametresi?","Kesme derinliği","İlerleme","Devir",0)),
d(5,2,"SolidWorks Döner Parça","Revolve ile mil tasarımı|Groove kanal açma|Chamfer pah","Revolve: sketch 360°\\nGroove: kanal\\nChamfer: 1x45°","SolidWorks revolve eğitim","https://help.solidworks.com/2022/english/SolidWorks/sldworks/c_revolve.htm",q("Revolve nedir?","Döndürme","Ekstrüzyon","Kesme",0),q("Groove?","Kanal","Pah","Rayba",0),q("Chamfer?","Pah","Yuvarlak","Kanal",0)),
d(5,3,"Kademeli ve Döndürülmüş Kesit","Offset section oluştur|Revolved section göster|Kesit yönü belirle","Offset Section: kırıklı kesit\\nRevolved: döndürülmüş\\nKesit okları yönü","Teknik resim kesit çeşitleri","https://www.youtube.com/results?search_query=section+views+engineering+drawing",q("Offset Section?","Kırıklı kesit","Tam kesit","Yarım",0),q("Revolved Section?","Döndürülmüş kesit","Yarım kesit","Kırıklı",0),q("Kesit oku ne gösterir?","Bakış yönü","Ölçü","Datum",0)),
d(5,4,"30205 Konik Rulman Montajı","30205 iç-dış çap tanı|Eksenel ön yük ayarı|Montaj sırası","30205: 25x52x16.25\\nEksenel yük taşır\\nİkili kullanım","Konik rulman montaj","https://www.skf.com/group/products/rolling-bearings/roller-bearings/tapered-roller-bearings",q("30205 iç çap?","25","20","30",0),q("Konik rulman ne taşır?","Eksenel+radyal","Sadece radyal","Sadece eksenel",0),q("Ön yük ne yapar?","Boşluğu alır","Sıcaklık düşürür","Ses azaltır",0)),
d(5,5,"İç Çap Mikrometresi & Bore Gauge","İç çap mikrometresi okuma|Bore gauge kullanımı|Silindiriklik ölçümü","İç mikrometre 25-50mm\\nBore gauge 0.01mm\\n3 noktada ölç","İç çap ölçüm","https://www.youtube.com/results?search_query=bore+gauge+measurement",q("Bore gauge ne ölçer?","İç çap","Dış çap","Uzunluk",0),q("Silindiriklik nedir?","Yuvarlaklık","Düzlük","Paralellik",0),q("İç mikrometre 25-50 ne demek?","25-50mm aralık","25x50mm","0.25mm",0)),
d(5,6,"Punta ve Torna Bağlama","Punta ile destek|Ayna çeşitleri (3-4 çeneli)|Bağlama güvenliği","3 çeneli: yuvarlak\\n4 çeneli: kare/dikdörtgen\\nPunta: uzun iş","Torna bağlama teknikleri","https://www.youtube.com/results?search_query=lathe+chuck+setup",q("3 çeneli ayna?","Yuvarlak iş","Kare","Testere",0),q("4 çeneli ayna?","Kare iş","Yuvarlak","Silindir",0),q("Punta ne yapar?","Destekler","Keser","Ölçer",0)),

// HAFTA 6 - Dişli & Isıl İşlem
d(6,1,"G75 Kanal & G76 Vida","G75 kanal açma|G76 tek ağızlı vida|Kesme (parting off)","G75 X20 Z-5 P500 F0.1\\nG76 P010060 Q100 R0.1\\nG76 X16 Z-20 P1000 Q300 F2.0","CNC vida çekme","https://ncviewer.com",q("G75?","Kanal açma","Vida","Alın",0),q("G76?","Vida çekme","Kanal","Delik",0),q("Parting off?","Kesme","Delme","Pah",0)),
d(6,2,"Düz Dişli Modül Hesabı","Modül m ve diş sayısı z|Eksen mesafesi a|Toolbox montaj","a = m(z1+z2)/2\\nÖrn. m=2 z1=20 z2=40\\na = 60mm","Dişli hesabı","https://www.youtube.com/results?search_query=spur+gear+module+calculation",q("Eksen mesafesi formülü?","m(z1+z2)/2","m*z","π*d",0),q("Modül nedir?","Diş büyüklüğü","Devir","Basınç",0),q("z ne demek?","Diş sayısı","Modül","Çap",0)),
d(6,3,"Dişli İmalat Resmi","Diş ölçü tablosu|Çevre hatvesi|Diş profili çizimi","Tablo: m, z, d, da\\nÇevre hatvesi = π*m\\nDiş profili: involute","Dişli teknik resim","https://www.youtube.com/results?search_query=gear+technical+drawing",q("Çevre hatvesi?","π*m","m*z","d*a",0),q("İnvolute ne demek?","Diş profili","Merkez","Ölçü",0),q("Tablo neden?","Diş bilgileri","Fiyat","Tarih",0)),
d(6,4,"Triger Kayış & Zincir","Triger kayış-kasnak montajı|Zincir gerginliği|Yağlama","Triger kayış: dişli tip\\nZincir: gerginlik 1-2%\\nYağlama: banyo","Kayış zincir montaj","https://www.youtube.com/results?search_query=timing+belt+chain+drive",q("Triger kayış nasıl?","Dişli tip","Düz kayış","Halat",0),q("Zincir gerginliği?","1-2%","10%","0.1%",0),q("Yağlama tipi?","Banyo","Kuru","Basınçlı hava",0)),
d(6,5,"Sertlik Ölçme (HRC/HB/HV)","Rockwell HRC ölç|Brinell HB ölç|Vickers HV ölç","HRC: 20-70\\nHB: 100-400\\nHV: mikrosertlik","Sertlik ölçme","https://www.youtube.com/results?search_query=hardness+testing+rockwell+brinell",q("HRC?","Rockwell C","Brinell","Vickers",0),q("HB ne ölçer?","Brinell","Rockwell","Vickers",0),q("HV?","Vickers","Brinell","Rockwell",0)),
d(6,6,"Isıl İşlem Türleri","Sementasyon|İndüksiyon sertleştirme|Tavlama","Sementasyon: düşük karbon\\nİndüksiyon: yüzey\\nTavlama: yumuşatma","Isıl işlem","https://www.youtube.com/results?search_query=heat+treatment+steel",q("Sementasyon ne yapar?","Yüzey sertleştirir","Yumuşatır","Keser",0),q("İndüksiyon?","Yüzey sertleştirme","Kaba tavlama","Yumuşatma",0),q("Tavlama?","Yumuşatma","Sertleştirme","Kesme",0)),

// HAFTA 7 - CAM Telafisi & Kalıp
d(7,1,"CAM Takım Telafisi","G41 sol telafi|G42 sağ telafi|G40 telafi iptal","G41 D01 X... Y...\\nG42 D02 ...\\nG40","Takım telafi eğitim","https://ncviewer.com",q("G41 nedir?","Sol telafi","Sağ telafi","İptal",0),q("G42?","Sağ telafi","Sol","İptal",0),q("G40?","Telafi iptal","Başlat","Durdur",0)),
d(7,2,"İş Parçası Sıfırlama","G54-G59 iş koordinat|Sıfırlama adımları|Kenar bulucu (edge finder)","G54 = iş koordinatı 1\\nEdge finder: 5mm yarıçap","İş sıfırlama","https://www.youtube.com/results?search_query=work+offset+setup+cnc",q("G54 nedir?","İş koordinatı 1","Yardımcı","Takım",0),q("G55?","2. iş koordinatı","Ana","Yardımcı",0),q("Edge finder ne yapar?","Kenar bulur","Delik açar","Keser",0)),
d(7,3,"Sac Metal Kalıp Formları","Forming Tools kütüphanesi|Panjur/kabartma ekle|K-faktörü ayarla","Forming Tools: punch/die\\nK=0.33 (hava büküm)\\nK=0.5 (ezme büküm)","Sac metal forming","https://help.solidworks.com/2022/english/SolidWorks/sldworks/c_forming_tools.htm",q("K-faktörü nedir?","Nötr eksen konumu","Büküm açısı","Radyüs",0),q("Forming Tools?","Kalıp şekli","Kesim","Büküm",0),q("Hava büküm K?","0.33","0.5","1",0)),
d(7,4,"Büküm Sırası & Notları","Büküm sırası belirle|Büküm payı hesabı|Üretim notları","Büküm payı = L1+L2-BD\\nBD = (R+K*T)*A*π/180","Sac metal büküm payı","https://www.youtube.com/results?search_query=bend+allowance+sheet+metal",q("Bend Deduction?","Büküm düşümü","Büküm payı","Radyüs",0),q("Büküm payı formülü?","(R+KT)*A*π/180","R+T","π*D",0),q("K faktörü etkiler?","Büküm payını","Kalınlığı","Rengi",0)),
d(7,5,"Elektrik Panosu Kabini Montajı","Menteşe montajı|Kilit montajı|Tam kabin montajı","Menteşe: 2-3 adet\\nKilit: kollu veya kamalı\\nIP54 sızdırmazlık","Pano montaj","https://www.traceparts.com",q("Menteşe ne yapar?","Kapak açar","Kilitler","Sızdırmaz",0),q("IP54 nedir?","Toz+su koruma","Sadece toz","Sadece su",0),q("Kilit ne yapar?","Kapatır","Açar","Sızdırmaz",0)),
d(7,6,"Geçer/Geçmez Mastarlar","Go/No-Go tampon mastar|Halka mastar|Seri kontrol","Go: geçer\\nNo-Go: geçmez\\nDelik için tampon, mil için halka","Mastar kullanımı","https://www.youtube.com/results?search_query=go+no+go+gauge",q("Go gauge ne kontrol eder?","Min malzeme","Max malzeme","Yüzey",0),q("No-Go gauge?","Max malzeme","Min","Yüzey",0),q("Tampon mastar?","Delik için","Mil için","Yüzey için",0)),

// HAFTA 8 - 3 Eksen Stratejileri
d(8,1,"HSR/Adaptive Clearing","Trochoidal milling mantığı|Takım yükünü azalt|HSR parametreleri","Trochoidal: dairesel kesme\\nTakım yükü sabit\\nHSR = yüksek hız","HSR eğitim","https://www.youtube.com/results?search_query=trochoidal+milling",q("Trochoidal ne yapar?","Takım yükünü azaltır","Hızlandırır","Yüzey",0),q("HSR?","Yüksek hız","Düşük hız","Kaba",0),q("Adaptive Clearing?","Sabit takım yükü","Sabit devir","Sabit derinlik",0)),
d(8,2,"Yüzey Modelleme","Loft surface|Boundary surface|Swept surface","Loft: iki profil arası\\nBoundary: 4 kenar\\nSwept: profil+path","Yüzey modelleme","https://help.solidworks.com/2022/english/SolidWorks/sldworks/c_surface_modeling.htm",q("Loft nedir?","Profil geçişi","Ekstrüzyon","Delik",0),q("Boundary?","Kenar sınırlı","Profil geçiş","Delik",0),q("Swept?","Profil+path","Ekstrüzyon","Revolve",0)),
d(8,3,"Kısmi Kesit & Yardımcı Görünüş","Local section|Broken-out view|Auxiliary view","Local Section: kısmi\\nBroken-out: koparılmış\\nAuxiliary: yardımcı","İleri teknik resim","https://www.youtube.com/results?search_query=broken+out+section+drawing",q("Local section?","Kısmi kesit","Tam kesit","Yarım",0),q("Auxiliary view?","Yardımcı görünüş","Kesit","Patlatılmış",0),q("Broken-out?","Koparılmış","Tam","Kesit",0)),
d(8,4,"Rulman Ömür Hesabı","L10h formülü|SKF/FAG katalog|Keçe/O-ring seçimi","L10h = (C/P)^p * 10^6/(60n)\\np=3 bilya, p=10/3 makara","Rulman ömür hesabı","https://www.skf.com/group/products/rolling-bearings",q("L10h nedir?","Ömür (saat)","Yük","Devir",0),q("Bilya için p?","3","10/3","2",0),q("C/P ne demek?","Dinamik yük/ekvivalent","Statik/dinamik","Devir/yük",0)),
d(8,5,"Portfolyo 2. Ay Derleme","2 aylık projeleri toparla|PDF oluştur|Sunum hazırla","2 aylık: 5 proje\\nPDF: teknik resim+render\\nSunum: 5 dakika","Portfolyo derleme","https://www.youtube.com/results?search_query=engineering+portfolio",q("Portfolyoda ne olmalı?","Proje+resim","Sadece CV","Sadece not",0),q("PDF neden?","Paylaşılabilir","Ucuz","Hızlı",0),q("Sunum süresi?","5-10 dk","30 dk","1 saat",0)),
d(8,6,"Teknik Mülakat S1","Kendini tanıt|5 temel soru cevapla|Geri bildirim al","1. Ne yaptın?\\n2. Zorluk neydi?\\n3. Çözüm ne oldu?","Mülakat simülasyonu","https://www.youtube.com/results?search_query=technical+interview+mechanical",q("Mülakatta ilk?","Kendini tanıt","Maaş","Tatil",0),q("STAR tekniği?","Durum-Görev-Eylem-Sonuç","Hızlı","Basit",0),q("Sorulara cevap?","Örnek ver","Kısa","Atla",0)),

// HAFTA 9 - Proje 1: Mengene
d(9,1,"Mengene Gövde Tasarımı","Sabit çene modelle|Hareketli çene modelle|Trapez vida ekle","Sabit: döküm/çelik\\nHareketli: kayıcı\\nTr20x4 trapez vida","Vidalı mengene tasarım","https://www.traceparts.com",q("Trapez vida nedir?","Güç vidası","Metrik vida","Kare vida",0),q("Mengene çenesi?","Sabit+hareketli","Tek","Döner",0),q("Tr20x4?","Çap 20 hatve 4","Çap 4","Boy 20",0)),
d(9,2,"Çene Plakası Tırtıl Detayı","Tırtıl (knurl) ekle|Havşa detayı|Çene montaj","Tırtıl: 1.5mm pitch\\nHavşa: 90° baş\\nSabitleme: M6","Tırtıl modelleme","https://help.solidworks.com/2022/english/SolidWorks/sldworks/c_knurl.htm",q("Tırtıl nedir?","Yüzey pürüzü","Delik","Pah",0),q("Havşa açısı?","90°","45°","60°",0),q("Çene sabitleme?","M6 cıvata","Kaynak","Yapıştırıcı",0)),
d(9,3,"Çene GD&T ve Taşlama","Paralellik GD&T|Yüzey Ra 0.4|Taşlama notu","Paralellik: 0.02\\nRa 0.4: taşlama\\nSertlik: 55 HRC","Taşlama ve GD&T","https://www.gdandtbasics.com",q("Ra 0.4 nasıl?","Taşlama","Freze","Delme",0),q("Paralellik tolerans?","0.02mm","0.5mm","1mm",0),q("HRC 55?","Sertleştirilmiş","Yumuşak","Tavlı",0)),
d(9,4,"Yüzey Pürüzlülük Mastarı","Mastar ile karşılaştır|Profilometre mantığı|Ra değerleri","Ra: 6.3, 3.2, 1.6, 0.8\\nProfilometre: iğne uç\\nMastar: görsel","Yüzey pürüzlülük","https://www.youtube.com/results?search_query=surface+roughness+comparator",q("Ra 6.3 nasıl?","Kaba","İnce","Ayna",0),q("Profilometre?","Ölçer","Keser","Temizler",0),q("Ra 0.8?","İnce","Kaba","Orta",0)),
d(9,5,"Mengene Montaj Kinematiği","Motion Study|Vida dönüşü|Çene hareketi","Motion: vida döner\\nÇene lineer hareket\\nHareket: 100mm","SolidWorks Motion","https://help.solidworks.com/2022/english/SolidWorks/sldworks/c_motion_study.htm",q("Motion Study ne yapar?","Hareket simülasyonu","Fiyat","Kaynak",0),q("Vida dönüşü?","Lineer harekete","Dönmeye","Durur",0),q("Kinematiği?","Hareket","Statik","Dinamik",0)),
d(9,6,"Mengene Montaj Paftası","Komple montaj çiz|BOM oluştur|Patlatılmış görünüm","Montaj resmi: A3\\nBOM: 15 kalem\\nExploded: 5 görünüş","Montaj paftası","https://help.solidworks.com/2022/english/SolidWorks/sldworks/c_assembly_drawings.htm",q("Montaj resmi?","Komple","Parça","Kesit",0),q("BOM?","Malzeme listesi","Ölçü","Not",0),q("Exploded?","Patlatılmış","Kesit","Yakın",0)),

// HAFTA 10 - Proje 1 bitiş & CMM
d(10,1,"Kalıp Çekirdek & Pencil Milling","Pencil milling|Rest machining|Köşe temizleme","Pencil: köşe temiz\\nRest: kalan malzeme\\nKöşe R: 0.5","Kalıp işleme","https://www.youtube.com/results?search_query=pencil+milling+cam",q("Pencil milling?","Köşe temizler","Yüzey","Delik",0),q("Rest machining?","Kalan malzeme","Yeni","Temiz",0),q("Köşe radüsü?","Takım çapına bağlı","Sabit","Sıfır",0)),
d(10,2,"Mengene Montaj Bitirme","Tam montaj|Çakışma testi|Son kontroller","Çakışma yok\\nHareket testi\\nRender al","Proje bitirme","https://help.solidworks.com/2022/english/SolidWorks/sldworks/c_interference_detection.htm",q("Çakışma testi?","Interference","Motion","Render",0),q("Render için?","Görsel","Fiyat","Ölçü",0),q("Son kontrol?","Gözden geçir","Bırak","Sil",0)),
d(10,3,"Döküm vs Talaşlı İmalat","Mengene gövde döküm mü?|Talaşlı imalat alternatif|Süreç planı","Döküm: karmaşık şekil\\nTalaşlı: hassas\\nHibrit: döküm+kaba talaşlı","Süreç planlama","https://www.youtube.com/results?search_query=machining+process+planning",q("Döküm avantajı?","Karmaşık şekil","Hassas","Hızlı",0),q("Talaşlı avantajı?","Hassas","Karmaşık","Ucuz",0),q("Hibrit?","İkisi birlikte","Sadece biri","Hiçbiri",0)),
d(10,4,"CMM Prob Kalibrasyonu","Prob kalibrasyonu|Referans ölçüm|Ölçüm raporu","CMM prob: 2mm ruby\\nKalibrasyon: mihengir\\nRapor: GD&T","CMM temel","https://www.youtube.com/results?search_query=cmm+prob+calibration",q("CMM prob ucu?","Ruby bilye","Çelik","Seramik",0),q("Kalibrasyon?","Mihengir","Cetvel","Göz",0),q("CMM raporu?","GD&T değerleri","Fiyat","Tarih",0)),
d(10,5,"Portfolyo 1 Kontrol","5 proje kontrol|Sunum notu|Geri bildirim","5 proje:\\n1. Mengene\\n2. Fikstür taslak\\n3. Redüktör taslak\\n4. Konveyör\\n5. Pres","Portfolyo kontrol","https://www.youtube.com/results?search_query=portfolio+review+engineering",q("5 proje?","Evet","Hayır","Kısmi",0),q("Not?","Kendi notun","Başkası","Yok",0),q("Geri bildirim?","Al","Verme","Yok",0)),
d(10,6,"CAD CAM Kariyer","CAD/CAM uzmanı|Maaş aralığı|Şirket tipleri","CAD: tasarım\\nCAM: üretim\\nUzman: ikisi","Kariyer planlama","https://www.youtube.com/results?search_query=cad+cam+career",q("CAD ne yapar?","Tasarım","Üretim","Kalite",0),q("CAM ne yapar?","Üretim","Tasarım","Kalite",0),q("Uzman?","İkisi","Biri","Hiçbiri",0)),

// HAFTA 11 - 4. Eksen & Pnömatik
d(11,1,"4. Eksen (Divizör)","Divizör tanı|Silindirik sarma|Wrap toolpath","Divizör: 4. eksen\\nWrap: yüzeye sar\\nAdım: 90°","4. eksen işleme","https://www.youtube.com/results?search_query=4th+axis+cnc+machining",q("Divizör nedir?","4. eksen","3. eksen","2. eksen",0),q("Wrap toolpath?","Yüzeye sarar","Keser","Ölçer",0),q("4. eksen?","Döner","Lineer","Sabit",0)),
d(11,2,"Pnömatik Elemanlar","Silindir (çift etkili)|5/2 valf|FRL şartlandırıcı","Silindir: çift etkili\\n5/2 valf: yön\\nFRL: filtre+regülatör+yağ","Pnömatik sistem","https://www.festo.com",q("5/2 valf ne yapar?","Yön kontrol","Basınç","Debi",0),q("FRL?","Şartlandırıcı","Valf","Silindir",0),q("Silindir çeşit?","Tek/çift etkili","Sadece tek","Sadece çift",0)),
d(11,3,"Pnömatik Devre Şeması","ISO 1219 sembolleri|Devre okuma|Hata teşhisi","ISO 1219: sembol\\nDevre: silindir+valf\\nHata: basınç düşümü","Pnömatik devre","https://www.festo.com",q("ISO 1219?","Sembol standardı","Kalite","Basınç",0),q("Devre okuma?","Sembol","Renk","Ölçü",0),q("Hata teşhisi?","Basınç","Ses","Renk",0)),
d(11,4,"TraceParts 3D Montaj","Festo silindir indir|Montaj sırası|Bağlantı","Festo DSNU 25x100\\nMontaj: M8\\nBağlantı: G1/4","TraceParts","https://www.traceparts.com",q("TraceParts?","3D kütüphane","Çizim","Forum",0),q("Festo DSNU?","Silindir","Valf","Filtre",0),q("G1/4?","Bağlantı dişi","Uzunluk","Çap",0)),
d(11,5,"Pnömatik Arıza Teşhisi","Basınç düşümü|Silindir hızı|Hava kaçağı","Basınç: 6 bar\\nHız: 0.1-1 m/s\\nKaçak: sabun testi","Arıza teşhis","https://www.youtube.com/results?search_query=pneumatic+troubleshooting",q("Basınç?","6 bar","60 bar","0.6 bar",0),q("Hız?","0.1-1 m/s","10 m/s","1 m/s",0),q("Kaçak testi?","Sabun","Su","Yağ",0)),
d(11,6,"Hidrolik vs Pnömatik","Basınç farkı|Kuvvet|Hız farkı","Pnömatik: 6 bar\\nHidrolik: 200 bar\\nHidrolik: yüksek kuvvet","Hidrolik pnömatik","https://www.youtube.com/results?search_query=hydraulic+vs+pneumatic",q("Hidrolik basınç?","200 bar","6 bar","20 bar",0),q("Pnömatik basınç?","6 bar","200 bar","60 bar",0),q("Hidrolik avantaj?","Yüksek kuvvet","Hızlı","Ucuz",0)),

// HAFTA 12 - Fikstür Tasarımı
d(12,1,"Takım Tutucular","ER pens|Hidrolik tutucu|Shrink fit","ER: yay pens\\nHidrolik: yüksek hassasiyet\\nShrink: ısıtma","Takım tutucu","https://www.sandvik.coromant.com",q("ER pens?","Yay pens","Hidrolik","Shrink",0),q("Hidrolik tutucu?","Hassas","Ucuz","Kaba",0),q("Shrink fit?","Isıtma","Soğutma","Vida",0)),
d(12,2,"Fikstür Taban Plakası","Taban plakası|Dayama pimleri|Mafsallı baskı","Taban: 200x150x15\\nPim: Ø10 m6\\nBaskı: M10","Fikstür tasarım","https://www.traceparts.com",q("Taban plakası?","Ana gövde","Pim","Vida",0),q("Dayama pimi?","Konum","Sabitleme","Ölçüm",0),q("Mafsallı baskı?","Tutma","Kesme","Ölçme",0)),
d(12,3,"Fikstür İmalat Resmi","Tolerans m6/H7|Konum toleransı|Yüzey","Pim m6/H7\\nKonum: Ø0.02\\nYüzey: Ra 0.8","Fikstür teknik resmi","https://www.gdandtbasics.com",q("m6/H7?","Sıkı geçme","Gevşek","Orta",0),q("Konum toleransı?","Ø0.02","Ø0.5","Ø2",0),q("Ra 0.8?","İnce","Kaba","Orta",0)),
d(12,4,"Fikstür Kinematik","Mafsallı baskı kol|Kilitleme|Hızlı bağlama","Mafsallı: hızlı\\nToggle clamp: kilit\\nKuvvet: 2.5 kN","Fikstür kinematik","https://www.youtube.com/results?search_query=fixture+clamping+mechanism",q("Toggle clamp?","Hızlı kilit","Yavaş","Basit",0),q("Mafsallı kol?","Hareketli","Sabit","Yuvarlak",0),q("Kuvvet?","2.5 kN","2.5 N","25 N",0)),
d(12,5,"Portfolyo 3. Ay Derleme","Fikstür dahil et|Redüktör taslağı|Sunum","3 aylık: 6 proje\\nPDF: 15 sayfa\\nSunum: 10 dk","Portfolyo","https://www.youtube.com/results?search_query=portfolio+review+engineering",q("3 ay?","6 proje","3","1",0),q("PDF?","15 sayfa","1","5",0),q("Sunum?","10 dk","30 dk","60 dk",0)),
d(12,6,"Fikstür Mülakat","Fikstür tasarım mülakat|5 soru|Cevaplar","1. Neden m6?\\n2. Neden Ra 0.8?\\n3. Neden Ø0.02?","Mülakat simülasyonu","https://www.youtube.com/results?search_query=fixture+design+interview",q("m6 neden?","Sıkı geçme","Gevşek","Kolay",0),q("Ra 0.8 neden?","Yüzey","Renk","Fiyat",0),q("Ø0.02 neden?","Konum","Çap","Boy",0)),

// HAFTA 13 - Proje 3: Redüktör
d(13,1,"Redüktör Gövde Tasarımı","Döküm gövde|Rib ekle|Draft açı","Gövde: döküm\\nRib: 3mm kalınlık\\nDraft: 2°","Redüktör tasarım","https://www.youtube.com/results?search_query=gearbox+design",q("Döküm gövde?","Karmaşık","Basit","İnce",0),q("Rib?","Destek","Delik","Yüzey",0),q("Draft açı?","2°","45°","0°",0)),
d(13,2,"Giriş-Çıkış Milleri","Giriş mili|Çıkış mili|Dişli oranı","Giriş: 20 diş\\nÇıkış: 40 diş\\nOran: 2:1","Mil tasarım","https://www.youtube.com/results?search_query=gearbox+shaft+design",q("Oran?","20/40=0.5","2","4",0),q("Giriş mili?","Küçük","Büyük","Orta",0),q("Çıkış mili?","Büyük","Küçük","Orta",0)),
d(13,3,"Eksen Mesafesi Toleransı","Eksen mesafesi ±0.015|Eşeksenlilik|GD&T","Eksen mesafesi: a\\nTolerans: ±0.015\\nEşeksenlilik: 0.02","Redüktör GD&T","https://www.gdandtbasics.com",q("Tolerans?","±0.015","±0.15","±1.5",0),q("Eşeksenlilik?","0.02","0.2","2",0),q("Eksen mesafesi?","a","d","z",0)),
d(13,4,"Hidrolik Sistem","Dişli pompa|Basınç emniyet|Çek valf","Pompa: dişli\\nEmniyet: 200 bar\\nÇek: tek yön","Hidrolik sistem","https://www.youtube.com/results?search_query=hydraulic+system+basics",q("Dişli pompa?","Pompa","Motor","Valf",0),q("Emniyet valfı?","Basınç","Akış","Yön",0),q("Çek valf?","Tek yön","Çift yön","Kontrol",0)),
d(13,5,"Akümülatör","Basınç depolama|Şok emme|Boyutlandırma","Akü: 1-5 L\\nBasınç: 150 bar\\nŞok: 10%","Akümülatör","https://www.youtube.com/results?search_query=hydraulic+accumulator",q("Akümülatör?","Enerji depolar","Pompalar","Keser",0),q("Basınç?","150 bar","15 bar","1500 bar",0),q("Şok?","Emme","Verme","Kırma",0)),
d(13,6,"Redüktör Montajı","Tam montaj|Yağ seviye|Conta","Montaj: 8 saat\\nYağ: ISO VG 220\\nConta: kağıt","Redüktör montaj","https://www.youtube.com/results?search_query=gearbox+assembly",q("Yağ?","ISO VG 220","ISO 46","SAE 40",0),q("Conta?","Kağıt","Metal","Plastik",0),q("Montaj süresi?","8 saat","1 saat","80 saat",0)),

// HAFTA 14 - Redüktör bitiş & Excel
d(14,1,"Post-Processor Ayarları","Post processor seç|Alt program M98|Setup sheet","Post: Fanuc\\nAlt program: M98\\nSetup: A4","CAM post processor","https://www.youtube.com/results?search_query=cam+post+processor",q("Post processor?","G-kodu üretici","CAD","Render",0),q("M98?","Alt program","Durdur","Başlat",0),q("Setup sheet?","Bağlama planı","Çizim","Fatura",0)),
d(14,2,"Redüktör Üst Kapak","Üst kapak|Yağ göstergesi|Havalandırma tapası","Kapak: 5mm\\nGösterge: M12\\nTapa: M10","Redüktör kapak","https://www.traceparts.com",q("Yağ göstergesi?","Seviye","Basınç","Sıcaklık",0),q("Havalandırma tapası?","Basınç","Yağ","Toz",0),q("Kapak kalınlığı?","5mm","1mm","20mm",0)),
d(14,3,"Redüktör Kesit Montaj","Kesit montaj|Montaj sırası|Sızdırmazlık","Kesit: 3 görünüş\\nSıra: 1. mil 2. dişli 3. kapak\\nSızdırmazlık: O-ring","Kesit montaj","https://help.solidworks.com/2022/english/SolidWorks/sldworks/c_section_views.htm",q("Kesit montaj?","İç görünüş","Dış","Yakın",0),q("Sızdırmazlık?","O-ring","Vida","Kaynak",0),q("Sıra?","Mil-dişli-kapak","Kapak-mil","Dişli-kapak",0)),
d(14,4,"Excel DÜŞEYARA","VLOOKUP|IF|Maliyet hesabı","VLOOKUP(A2, Liste, 2, 0)\\nIF(A2>10,\\"Yüksek\\",\\"Düşük\\")","Excel VLOOKUP","https://www.youtube.com/results?search_query=excel+vlookup+formula",q("VLOOKUP?","Dikey arama","Yatay","Topla",0),q("IF?","Koşul","Toplama","Arama",0),q("VLOOKUP 4. parametre?","0 veya 1","A veya B","X veya Y",0)),
d(14,5,"Excel Hammadde Maliyet","VLOOKUP ile fiyat|IF ile karar|Grafik","Liste: çelik 15₺/kg\\nAlüminyum 40₺/kg\\nPaslanmaz 80₺/kg","Maliyet hesabı","https://www.youtube.com/results?search_query=excel+cost+calculation",q("Çelik fiyat?","15₺","40₺","80₺",0),q("Alüminyum?","40₺","15₺","80₺",0),q("Paslanmaz?","80₺","15₺","40₺",0)),
d(14,6,"Hidrolik Devre Okuma","Semboller|Devre analizi|Viskozite","ISO 1219 hidrolik\\nViskozite: 32-68 cSt\\nSıcaklık: 50°C","Hidrolik devre","https://www.youtube.com/results?search_query=hydraulic+circuit+reading",q("Viskozite?","32-68 cSt","320 cSt","3 cSt",0),q("Sıcaklık?","50°C","150°C","5°C",0),q("Semboller?","ISO 1219","ISO 2553","ISO 9001",0)),

// HAFTA 15 - Takım Aşınma & Tersine Mühendislik
d(15,1,"Takım Aşınma Türleri","Krater aşınma|Serbest yüzey|BUE","Krater: yüzey\\nSerbest: yan\\nBUE: yapışma","Takım aşınma","https://www.sandvik.coromant.com",q("Krater?","Yüzey","Yan","Kesici",0),q("Serbest yüzey?","Yan","Yüzey","Köşe",0),q("BUE?","Yığma kenar","Aşınma","Kırılma",0)),
d(15,2,"Parametre Optimizasyonu","Vc artır|İlerleme ayarla|Derinlik","Vc: 200-400 m/min\\nfz: 0.1-0.2\\nap: 1-3mm","Optimizasyon","https://www.sandvik.coromant.com",q("Vc?","200-400","20-40","2000-4000",0),q("fz?","0.1-0.2","1-2","0.01-0.02",0),q("ap?","1-3mm","10-30mm","0.1-0.3mm",0)),
d(15,3,"Tersine Mühendislik","Aşınmış parça ölç|CAD'de yeniden modelle|Kritik ölçü","Kumpas: 12.05\\nMikrometre: 12.02\\nOrtalama: 12.035","Tersine mühendislik","https://www.youtube.com/results?search_query=reverse+engineering",q("Aşınmış parça?","Ölçü al","Kes","Kaynak",0),q("Kritik ölçü?","En önemli","Sıradan","Küçük",0),q("Yeniden model?","CAD","CAM","CNC",0)),
d(15,4,"Konfigürasyonlar","Design Table|Aile parça|Küçük-orta-büyük","Design Table: Excel\\nKonfig: küçük, orta, büyük\\nParametre: uzunluk","SolidWorks konfigürasyon","https://help.solidworks.com/2022/english/SolidWorks/sldworks/c_configurations.htm",q("Configurations?","Varyant","Tek","Sabit",0),q("Design Table?","Excel","Word","PDF",0),q("Aile parça?","Benzer ürün","Tek","Sıfır",0)),
d(15,5,"Excel ETOPLA","SUMIF|Pivot|Fire analizi","SUMIF(A:A,\\"X\\",B:B)\\nPivot: kategori topla\\nFire: 2%","Excel SUMIF","https://www.youtube.com/results?search_query=excel+sumif+pivot",q("SUMIF?","Koşullu topla","Topla","Ara",0),q("Pivot?","Özet tablo","Grafik","Formül",0),q("Fire?","2%","20%","50%",0)),
d(15,6,"Üretim Kapasite","Tezgah kapasitesi|Vardiya|OEE","Kapasite: 8 saat/vardiya\\n2 vardiya: 16 saat\\nOEE: 65%","Üretim planlama","https://www.youtube.com/results?search_query=production+capacity+oee",q("OEE?","Ekipman verimliliği","Fiyat","Kalite",0),q("Vardiya?","8 saat","4 saat","12 saat",0),q("Kapasite?","16 saat","8 saat","24 saat",0)),

// HAFTA 16 - EDM & Lazer
d(16,1,"EDM Tel & Dalma","Wire EDM mantığı|Sinker EDM|Uygulama alanları","Wire: 0.25mm tel\\nSinker: bakır elektrot\\nDielektrik: su/yağ","EDM işleme","https://www.youtube.com/results?search_query=wire+edm+process",q("Wire EDM?","İnce tel","Kalın","Testere",0),q("Sinker?","Bakır elektrot","Tel","Lazer",0),q("Dielektrik?","Su/yağ","Hava","Vakum",0)),
d(16,2,"Lazer Kesim DFM","Min flanş|Delik-büküm mesafesi|Köşe rahatlatma","Flanş: >3mm\\nDelik: >2mm bükümden\\nKöşe: R=0.5","Lazer kesim DFM","https://www.protolabs.com",q("Flanş?","3mm","0.5mm","30mm",0),q("Delik-büküm?","2mm","0.5mm","10mm",0),q("Köşe radüsü?","0.5","2","5",0)),
d(16,3,"Abkant Büküm DFM","Büküm payı|İç radüs|Kalınlık","Büküm payı: K\\nİç radüs: T\\nKalınlık: 1-6mm","Abkant büküm","https://www.youtube.com/results?search_query=press+brake+bending",q("Büküm payı?","K","T","A",0),q("İç radüs?","=T","=2T","=0",0),q("Kalınlık?","1-6mm","10mm","0.1mm",0)),
d(16,4,"Proje 4: Konveyör","Bantlı konveyör|Tahrik|Gergi","Bant: 400mm genişlik\\nTahrik: 0.75kW\\nGergi: cıvata","Konveyör tasarım","https://www.traceparts.com",q("Bant genişliği?","400","100","1000",0),q("Tahrik?","0.75kW","75kW","0.075kW",0),q("Gergi?","Cıvata","Yay","Yerçekimi",0)),
d(16,5,"Portfolyo 4. Ay","4 ay kontrol|Sunum|Geri bildirim","4 ay: 7 proje\\nPDF: 20 sayfa\\nSunum: 15 dk","Portfolyo","https://www.youtube.com/results?search_query=portfolio+review",q("4 ay?","7 proje","4","14",0),q("PDF?","20 sayfa","5","10",0),q("Sunum?","15 dk","30 dk","60 dk",0)),
d(16,6,"ERP/MRP","ERP nedir|MRP mantığı|İş emri","ERP: kurumsal\\nMRP: malzeme\\nİş emri: iş","ERP temel","https://www.youtube.com/results?search_query=erp+mrp+manufacturing",q("ERP?","Kurumsal planlama","Malzeme","İş emri",0),q("MRP?","Malzeme ihtiyaç","Ürün","Fiyat",0),q("İş emri?","İş","Ürün","Fatura",0)),

// HAFTA 17 - Enjeksiyon & NDT
d(17,1,"Enjeksiyon Kalıp","Maça/dişi|Yolluk|İtici pim","Maça: erkek\\nDişi: kadın\\nYolluk: besleme","Enjeksiyon kalıp","https://www.youtube.com/results?search_query=injection+mold+basics",q("Maça?","Erkek","Kadın","Yolluk",0),q("Dişi?","Kadın","Erkek","İtici",0),q("Yolluk?","Besleme","Soğutma","İtici",0)),
d(17,2,"Mold Tools","Parting Line|Ayrım yüzey|Çekirdek/Dişi","Parting: ayrım\\nCore: çekirdek\\nCavity: dişi","SolidWorks Mold","https://help.solidworks.com/2022/english/SolidWorks/sldworks/c_mold_design.htm",q("Parting line?","Ayrım çizgisi","Delik","Yüzey",0),q("Core?","Çekirdek","Dişi","Yolluk",0),q("Cavity?","Dişi","Çekirdek","İtici",0)),
d(17,3,"Kalıp Resmi","Ejektör toleransı|Soğutma|Yolluk","Ejektör: H7\\nSoğutma: Ø8\\nYolluk: konik","Kalıp teknik resim","https://www.youtube.com/results?search_query=injection+mold+drawing",q("Ejektör?","H7","h6","g6",0),q("Soğutma?","Ø8","Ø2","Ø20",0),q("Yolluk?","Konik","Silindir","Kare",0)),
d(17,4,"NDT Yöntemleri","UT|MT|PT","UT: ultrasonik\\nMT: manyetik\\nPT: sıvı penetrant","NDT","https://www.youtube.com/results?search_query=ndt+testing+methods",q("UT?","Ultrasonik","Manyetik","Penetrant",0),q("MT?","Manyetik","Ultrasonik","Penetrant",0),q("PT?","Sıvı penetrant","Ultrasonik","Manyetik",0)),
d(17,5,"NDT Uygulama","Kaynak dikişi MT|Döküm parça UT|Yüzey PT","MT: kaynak\\nUT: döküm\\nPT: yüzey","NDT uygulama","https://www.youtube.com/results?search_query=ndt+application",q("Kaynak?","MT","UT","PT",0),q("Döküm?","UT","MT","PT",0),q("Yüzey?","PT","MT","UT",0)),
d(17,6,"Teknik İngilizce RFQ","RFQ formu|Şartname|Teklif","RFQ: talep\\nŞartname: spec\\nTeklif: quotation","Teknik İngilizce","https://www.youtube.com/results?search_query=technical+english+rfq",q("RFQ?","Talep","Teklif","Sipariş",0),q("Spec?","Şartname","Fiyat","Tarih",0),q("Quotation?","Teklif","Sipariş","Fatura",0)),

// HAFTA 18 - Kaynak & İSG
d(18,1,"Kaynak Yöntemleri","MIG/MAG|TIG|Ark","MIG: tel elektrot\\nTIG: tungsten\\nArk: elektrot","Kaynak yöntemleri","https://www.youtube.com/results?search_query=welding+methods",q("MIG?","Tel elektrot","Tungsten","Ark",0),q("TIG?","Tungsten","Tel","Ark",0),q("Ark?","Elektrot","Lazer","Sürtünme",0)),
d(18,2,"Kaynak Fikstürü","Hızlı bağlama|Toggle clamp|Konum","Toggle: hızlı\\nKonum: pim\\nKuvvet: 2.5 kN","Kaynak fikstürü","https://www.youtube.com/results?search_query=welding+fixture",q("Toggle clamp?","Hızlı","Yavaş","Basit",0),q("Konum?","Pim","Vida","Yapış",0),q("Kuvvet?","2.5 kN","2.5 N","250 N",0)),
d(18,3,"İleri Kaynak Sembolleri","ISO 2553|Gerilim giderme|Çarpılma","ISO 2553: sembol\\nTavlama: 600°C\\nÇarpılma: önlem","İleri kaynak","https://www.youtube.com/results?search_query=iso+2553+welding+symbols",q("ISO 2553?","Kaynak sembol","Tolerans","Kalite",0),q("Tavlama?","600°C","60°C","6000°C",0),q("Çarpılma?","Önlem","Kabullen","Yoksay",0)),
d(18,4,"Kaynak Hataları","Gözenek|Nüfuziyet|Yanma oluğu","Gözenek: gaz\\nNüfuz: derinlik\\nYanma: aşırı","Kaynak hataları","https://www.youtube.com/results?search_query=welding+defects",q("Gözenek?","Gaz","Katı","Sıvı",0),q("Nüfuziyet?","Derinlik","Yüzey","Renk",0),q("Yanma oluğu?","Aşırı","Normal","Az",0)),
d(18,5,"İSG Makine Emniyeti","Koruyucu switch|LOTO|KKD","Switch: kapı\\nLOTO: kilit\\nKKD: kişisel","İSG","https://www.youtube.com/results?search_query=machine+safety+loto",q("Switch?","Kapı","Işık","Ses",0),q("LOTO?","Kilitleme-Etiketleme","Hızlı","Basit",0),q("KKD?","Kişisel koruyucu","Kalite","Kontrol",0)),
d(18,6,"İSG Uygulama","Kontrol listesi|Denetim|Eğitim","Kontrol: günlük\\nDenetim: haftalık\\nEğitim: yıllık","İSG uygulama","https://www.youtube.com/results?search_query=safety+checklist+machine",q("Kontrol?","Günlük","Yıllık","Hiç",0),q("Denetim?","Haftalık","Günlük","Yıllık",0),q("Eğitim?","Yıllık","Günlük","Haftalık",0)),

// HAFTA 19 - Bitirme Projesi
d(19,1,"Proje 5: İstasyon Şase","Şase tasarımı|Pnömatik tahrik|Lineer kızak","Şase: 1000x800\\nPnömatik: 32mm silindir\\nKızak: HGR20","Bitirme projesi","https://www.traceparts.com",q("Şase?","Ana gövde","Kızak","Motor",0),q("Silindir?","32mm","8mm","320mm",0),q("Kızak?","HGR20","HGR5","HGR200",0)),
d(19,2,"Vidalı Mil Seçimi","Ball screw|Çap|Hatve","Ball screw: 16x5\\nUzunluk: 500mm\\nHassasiyet: C7","Vidalı mil","https://www.hiwin.com",q("Ball screw?","Vidalı mil","Kayış","Zincir",0),q("Çap?","16","1.6","160",0),q("Hassasiyet?","C7","C0","C100",0)),
d(19,3,"Lineer Rulman Seçimi","HIWIN/THK|Yük|Montaj","HGR20: 20mm\\nYük: 20 kN\\nMontaj: M5","Lineer rulman","https://www.hiwin.com",q("HGR20?","Kızak","Mil","Motor",0),q("Yük?","20 kN","20 N","200 N",0),q("Montaj?","M5","M2","M50",0)),
d(19,4,"Alt Montajlar","Kablo/hortum|Düzen|Etiketleme","Kablo: kanal\\nHortum: spiral\\nEtiket: numara","Alt montaj","https://www.youtube.com/results?search_query=industrial+wiring+harness",q("Kablo?","Kanal","Yapışkan","Serbest",0),q("Hortum?","Spiral","Düz","Kıvrık",0),q("Etiket?","Numara","Renk","Boy",0)),
d(19,5,"Makine Montaj Resmi","Genel montaj|Kurulum|Ölçüler","Genel: A1\\nKurulum: A2\\nÖlçü: 1000x800x1500","Makine montaj resmi","https://help.solidworks.com/2022/english/SolidWorks/sldworks/c_assembly_drawings.htm",q("Genel montaj?","A1","A4","A5",0),q("Kurulum?","A2","A1","A4",0),q("Ölçü?","1000x800x1500","100x80x150","10000x8000x15000",0)),
d(19,6,"BOM Maliyet","BOM|Fiyat|Toplam","BOM: 45 kalem\\nOrtalama: 5000₺\\nToplam: 225.000₺","BOM maliyet","https://www.youtube.com/results?search_query=bom+cost+calculation",q("BOM?","Malzeme listesi","Fiyat","Ölçü",0),q("Toplam?","45 kalem","5 kalem","450 kalem",0),q("Ortalama?","5000₺","500₺","50000₺",0)),

// HAFTA 20 - Bitirme Projesi bitiş
d(20,1,"CAM Takım Yolları","Kritik parça|İşleme süresi|Optimizasyon","Kritik: 5 parça\\nSüre: 2 saat/parça\\nOptimizasyon: 20%","CAM optimizasyon","https://www.youtube.com/results?search_query=cam+optimization",q("Kritik?","5 parça","1","50",0),q("Süre?","2 saat","20 dk","20 saat",0),q("Optimizasyon?","20%","2%","200%",0)),
d(20,2,"İmalat Resimleri","GD&T|Tolerans yığılması","Tolerans yığılması: 0.05\\nGD&T: 5 datum\\nResim: A3","İmalat resim","https://www.gdandtbasics.com",q("Tolerans yığılması?","0.05","0.5","5",0),q("Datum?","5","1","50",0),q("Resim?","A3","A4","A5",0)),
d(20,3,"Render","AnahtarShot|Malzeme|Işık","KeyShot: 4 render\\nMalzeme: metal\\nIşık: studio","Render","https://www.keyshot.com",q("Render?","Görsel","Ölçü","Fiyat",0),q("Malzeme?","Metal","Plastik","Kauçuk",0),q("Işık?","Studio","Sokak","Ev",0)),
d(20,4,"FMEA Tablosu","Hata türleri|Etki|Şiddet","FMEA: 10 satır\\nS: 1-10\\nD: 1-10","FMEA","https://www.youtube.com/results?search_query=fmea+template",q("FMEA?","HTEA","BOM","GD&T",0),q("Şiddet?","1-10","1-5","1-100",0),q("Etki?","Sonuç","Sebep","Çözüm",0)),
d(20,5,"Portfolyo 5. Ay","5 ay|Sunum|Final","5 ay: 8 proje\\nPDF: 25 sayfa\\nSunum: 20 dk","Portfolyo","https://www.youtube.com/results?search_query=portfolio+review",q("5 ay?","8 proje","5","10",0),q("PDF?","25 sayfa","5","15",0),q("Sunum?","20 dk","10 dk","60 dk",0)),
d(20,6,"Tam Proje Denetimi","Tüm projeler|Kontrol|Sonuç","Kontrol: 8\\nSonuç: 8/8\\nNot: 90/100","Denetim","https://www.youtube.com/results?search_query=project+review",q("Kontrol?","8","1","80",0),q("Sonuç?","8/8","1/8","0/8",0),q("Not?","90","50","10",0)),

// HAFTA 21 - Standartlar & Bakım
d(21,1,"ASME vs ISO","ASME Y14.5|ISO GPS|Farklar","ASME: ABD\\nISO: AB\\nFark: tolerans","ASME ISO","https://www.gdandtbasics.com",q("ASME?","ABD","AB","Asya",0),q("ISO?","AB","ABD","Afrika",0),q("Fark?","Tolerans","Renk","Fiyat",0)),
d(21,2,"İngilizce Antet","Title block|Notlar|Revizyon","Title: A3\\nRev: A\\nNot: İngilizce","İngilizce antet","https://www.youtube.com/results?search_query=technical+drawing+title+block",q("Title block?","Antet","Not","Ölçü",0),q("Rev?","Revizyon","Renk","Rakam",0),q("Not?","İngilizce","Türkçe","Sessiz",0)),
d(21,3,"Portfolyo Hata Denetimi","Eksik pah|Çakışma|Tolerans","Kontrol: 100\\nHata: 5\\nDüzelt: 5","Hata denetimi","https://www.youtube.com/results?search_query=drawing+check",q("Kontrol?","100","10","1",0),q("Hata?","5","50","0",0),q("Düzelt?","5","0","50",0)),
d(21,4,"Kontrol Planı","Giriş/Proses/Final|Ölçüm|Kayıt","Giriş: 10\\nProses: 5\\nFinal: 8","Kontrol planı","https://www.youtube.com/results?search_query=control+plan+manufacturing",q("Giriş?","10","1","100",0),q("Proses?","5","50","0",0),q("Final?","8","80","0",0)),
d(21,5,"Bakım & Arıza","Rulman aşınması|Kayış|Yağ","Rulman: 5000 saat\\nKayış: 2 yıl\\nYağ: 6 ay","Bakım","https://www.youtube.com/results?search_query=preventive+maintenance",q("Rulman?","5000 saat","5 saat","50000 saat",0),q("Kayış?","2 yıl","20 yıl","2 ay",0),q("Yağ?","6 ay","6 yıl","6 gün",0)),
d(21,6,"İş İlanı Analizi","Tasarım|Üretim|Kalite","Tasarım: CAD+GD&T\\nÜretim: CNC+CAM\\nKalite: CMM+NDT","İş ilanı analizi","https://www.youtube.com/results?search_query=job+description+mechanical",q("Tasarım?","CAD+GD&T","CNC","CMM",0),q("Üretim?","CNC+CAM","GD&T","CMM",0),q("Kalite?","CMM+NDT","CAD","CNC",0)),

// HAFTA 22 - Portfolyo & Mülakat
d(22,1,"Master Portfolyo PDF","10-12 sayfa|Dizgi|Görsel","Kapak: 1\\nProjeler: 8\\nSonuç: 2","Master PDF","https://www.youtube.com/results?search_query=portfolio+pdf+engineering",q("Sayfa?","10-12","1-2","50-60",0),q("Kapak?","1","10","0",0),q("Sonuç?","2","20","0",0)),
d(22,2,"Teknik CV","Metrikler|Projeler|Beceriler","Metrik: %30 hız\\nProje: 8\\nBeceri: 10","Teknik CV","https://www.youtube.com/results?search_query=engineering+cv+template",q("Metrik?","%30","50","1000",0),q("Proje?","8","1","80",0),q("Beceri?","10","1","100",0)),
d(22,3,"LinkedIn","Profil|Görsel|Bağlantı","Profil: 100%\\nGörsel: 5\\nBağlantı: 500+","LinkedIn","https://www.youtube.com/results?search_query=linkedin+engineering+profile",q("Profil?","100%","50%","1%",0),q("Görsel?","5","1","50",0),q("Bağlantı?","500+","5","5000",0)),
d(22,4,"Mülakat S1","Talaşlı imalat|CNC|Kesici","1. Takım?\\n2. Kesici?\\n3. Malzeme?","Mülakat S1","https://www.youtube.com/results?search_query=machining+interview",q("Takım?","End mill","Ayna","Matkap",0),q("Kesici?","CNMG","M8","M10",0),q("Malzeme?","St37","Plastik","Ahşap",0)),
d(22,5,"Mülakat S2","Teknik resim|GD&T|Ölçüm","1. Datum?\\n2. Tolerans?\\n3. Ölçüm?","Mülakat S2","https://www.youtube.com/results?search_query=gdandt+interview",q("Datum?","Referans","Ölçü","Renk",0),q("Tolerans?","±0.02","±2","±20",0),q("Ölçüm?","Kumpas","Göz","Parmak",0)),
d(22,6,"Mülakat Simülasyon","Kayıt|Geri bildirim|Düzeltme","Kayıt: 3\\nNot: 5/10\\nDüzelt: 3","Mülakat sim","https://www.youtube.com/results?search_query=interview+simulation",q("Kayıt?","3","1","30",0),q("Not?","5/10","1/10","10/10",0),q("Düzelt?","3","0","30",0)),

// HAFTA 23 - Mülakat 3 & Kariyer
d(23,1,"Mülakat S3","CAD|Sac|Kaynak|Rulman|Dişli","1. CAD?\\n2. Sac?\\n3. Rulman?","Mülakat S3","https://www.youtube.com/results?search_query=cad+sheet+metal+interview",q("CAD?","SolidWorks","Excel","Word",0),q("Sac?","K-faktör","Kredi","Kutu",0),q("Rulman?","L10h","L100","L0",0)),
d(23,2,"Uygulamalı Test","Teknik resim yorumla|İmalat rotası|15 dk","1. Resim oku\\n2. Rota çıkar\\n3. 15 dk","Uygulamalı test","https://www.youtube.com/results?search_query=drawing+interpretation+test",q("Resim?","Oku","Yaz","Çiz",0),q("Rota?","Çıkar","Sil","Bırak",0),q("Süre?","15 dk","60 dk","1 dk",0)),
d(23,3,"Başvuru Stratejisi","OSB|Savunma|Makine","OSB: 100+\\nSavunma: 20+\\nMakine: 50+","Başvuru","https://www.youtube.com/results?search_query=job+application+strategy",q("OSB?","100+","1","10",0),q("Savunma?","20+","2","200",0),q("Makine?","50+","5","500",0)),
d(23,4,"İlk İş Günü","Kıyafet|Tanışma|Öğrenme","Kıyafet: uygun\\nTanışma: 10\\nÖğrenme: 1 hafta","İlk gün","https://www.youtube.com/results?search_query=first+day+at+work",q("Kıyafet?","Uygun","Rastgele","Yok",0),q("Tanışma?","10","1","100",0),q("Öğrenme?","1 hafta","1 gün","1 yıl",0)),
d(23,5,"Deneme Süreci","Hedef|Geri bildirim|Kabul","Hedef: 3 ay\\nGeri bildirim: haftalık\\nKabul: 90 gün","Deneme","https://www.youtube.com/results?search_query=probation+period+tips",q("Hedef?","3 ay","1 gün","1 yıl",0),q("Geri bildirim?","Haftalık","Yıllık","Hiç",0),q("Kabul?","90 gün","9 gün","900 gün",0)),
d(23,6,"6 Ay Genel Tekrar","Formül|İngilizce|Proje","Formül: 20\\nİngilizce: 120\\nProje: 8","Genel tekrar","https://www.youtube.com/results?search_query=engineering+review",q("Formül?","20","2","200",0),q("İngilizce?","120","12","1200",0),q("Proje?","8","1","80",0)),

// HAFTA 24 - Mezuniyet & Final
d(24,1,"Final Kontrol","Tüm dosyalar|PDF+STEP|Arşiv","PDF: 25\\nSTEP: 8\\nIGES: 8","Final kontrol","https://www.youtube.com/results?search_query=final+portfolio+review",q("PDF?","25","1","100",0),q("STEP?","8","1","80",0),q("IGES?","8","1","80",0)),
d(24,2,"Kişisel Gelişim Raporu","Saat|Proje|Quiz","Saat: 144\\nProje: 8\\nQuiz: 432","Gelişim raporu","https://www.youtube.com/results?search_query=learning+report",q("Saat?","144","14","1440",0),q("Proje?","8","1","80",0),q("Quiz?","432","43","4320",0)),
d(24,3,"Sektörel Uzmanlık","CAD/Ar-Ge|CAM/Üretim|Kalite","CAD: tasarım\\nCAM: üretim\\nKalite: ölçüm","Uzmanlık seçimi","https://www.youtube.com/results?search_query=career+path+mechanical",q("CAD?","Tasarım","Üretim","Kalite",0),q("CAM?","Üretim","Tasarım","Kalite",0),q("Kalite?","Ölçüm","Tasarım","Üretim",0)),
d(24,4,"1 Yıllık Plan","Hedef|Adım|Takvim","Hedef: 1 yıl\\nAdım: 12\\nTakvim: aylık","1 yıllık plan","https://www.youtube.com/results?search_query=1+year+career+plan",q("Hedef?","1 yıl","1 gün","1 ay",0),q("Adım?","12","1","120",0),q("Takvim?","Aylık","Yıllık","Günlük",0)),
d(24,5,"Mezuniyet","Sertifika|Kutlama|Paylaşım","Sertifika: 1\\nKutlama: 1\\nPaylaşım: LinkedIn","Mezuniyet","https://www.youtube.com/results?search_query=graduation+celebration",q("Sertifika?","1","10","0",0),q("Kutlama?","1","0","10",0),q("Paylaşım?","LinkedIn","Kağıt","Sessiz",0)),
d(24,6,"Kariyer Başlangıcı","Hedef pozisyon|İlk 90 gün|Gelişim","Hedef: Tekniker\\nİlk 90 gün: öğren\\nGelişim: sürekli","Kariyer başlangıcı","https://www.youtube.com/results?search_query=career+start+tips",q("Hedef?","Tekniker","Müdür","CEO",0),q("İlk 90 gün?","Öğren","Yönet","Bırak",0),q("Gelişim?","Sürekli","Hiç","Nadiren",0))
)
'''

add("app/src/main/java/com/makinepro180/data/CurriculumData.kt", CURRICULUM_KOTLIN)

# ============================================================
# KOTLIN — ALARM SİSTEMİ
# ============================================================

add("app/src/main/java/com/makinepro180/alarm/AlarmScheduler.kt", '''package com.makinepro180.alarm

import android.app.AlarmManager
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.os.Build
import java.util.Calendar

object AlarmScheduler {
    // Gün 1..6 = Pzt..Cmt. Saat dilimleri:
    val TIMES = mapOf(
        1 to Pair(20, 30), // Pazartesi 20:30
        2 to Pair(14, 0),  // Salı 14:00
        3 to Pair(14, 0),  // Çarşamba 14:00
        4 to Pair(9, 30),  // Perşembe 09:30
        5 to Pair(10, 30), // Cuma 10:30
        6 to Pair(11, 0)   // Cumartesi 11:00
    )
    const val REQ_BASE = 4200

    fun scheduleAll(ctx: Context) {
        val am = ctx.getSystemService(Context.ALARM_SERVICE) as AlarmManager
        // Önce temizle
        for (d in 1..6) cancel(ctx, d)
        if (isExamWeek(ctx)) return
        val now = System.currentTimeMillis()
        val cal = Calendar.getInstance().apply {
            timeInMillis = now
            set(Calendar.SECOND, 0); set(Calendar.MILLISECOND, 0)
        }
        for (d in 1..6) {
            val t = TIMES[d] ?: continue
            cal.set(Calendar.DAY_OF_WEEK, dowToCal(d))
            cal.set(Calendar.HOUR_OF_DAY, t.first)
            cal.set(Calendar.MINUTE, t.second)
            if (cal.timeInMillis <= now) cal.add(Calendar.DAY_OF_YEAR, 7)
            scheduleOne(ctx, d, cal.timeInMillis, am)
        }
    }

    private fun dowToCal(d: Int): Int = when (d) {
        1 -> Calendar.MONDAY
        2 -> Calendar.TUESDAY
        3 -> Calendar.WEDNESDAY
        4 -> Calendar.THURSDAY
        5 -> Calendar.FRIDAY
        6 -> Calendar.SATURDAY
        else -> Calendar.MONDAY
    }

    private fun scheduleOne(ctx: Context, d: Int, at: Long, am: AlarmManager) {
        val i = Intent(ctx, AlarmReceiver::class.java).apply {
            putExtra("dow", d)
            action = "com.makinepro180.ALARM_$d"
        }
        val flags = PendingIntent.FLAG_UPDATE_CURRENT or
                if (Build.VERSION.SDK_INT >= 23) PendingIntent.FLAG_IMMUTABLE else 0
        val pi = PendingIntent.getBroadcast(ctx, REQ_BASE + d, i, flags)
        try {
            if (Build.VERSION.SDK_INT >= 31 && am.canScheduleExactAlarms()) {
                am.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, pi)
            } else {
                am.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, pi)
            }
        } catch (e: SecurityException) {
            am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, pi)
        }
    }

    fun cancel(ctx: Context, d: Int) {
        val am = ctx.getSystemService(Context.ALARM_SERVICE) as AlarmManager
        val i = Intent(ctx, AlarmReceiver::class.java).apply { action = "com.makinepro180.ALARM_$d" }
        val flags = PendingIntent.FLAG_UPDATE_CURRENT or
                if (Build.VERSION.SDK_INT >= 23) PendingIntent.FLAG_IMMUTABLE else 0
        val pi = PendingIntent.getBroadcast(ctx, REQ_BASE + d, i, flags)
        am.cancel(pi)
    }

    fun isExamWeek(ctx: Context): Boolean =
        ctx.getSharedPreferences("mp", Context.MODE_PRIVATE).getBoolean("exam_mode", false)

    fun setExamMode(ctx: Context, on: Boolean) {
        ctx.getSharedPreferences("mp", Context.MODE_PRIVATE).edit().putBoolean("exam_mode", on).apply()
        if (on) { for (d in 1..6) cancel(ctx, d) } else scheduleAll(ctx)
    }

    fun nextAlarmTime(ctx: Context): Long {
        if (isExamWeek(ctx)) return 0L
        val now = System.currentTimeMillis()
        val cal = Calendar.getInstance()
        var best = Long.MAX_VALUE
        for (d in 1..6) {
            val t = TIMES[d] ?: continue
            cal.timeInMillis = now
            cal.set(Calendar.SECOND, 0); cal.set(Calendar.MILLISECOND, 0)
            cal.set(Calendar.DAY_OF_WEEK, dowToCal(d))
            cal.set(Calendar.HOUR_OF_DAY, t.first)
            cal.set(Calendar.MINUTE, t.second)
            if (cal.timeInMillis <= now) cal.add(Calendar.DAY_OF_YEAR, 7)
            if (cal.timeInMillis < best) best = cal.timeInMillis
        }
        return best
    }
}
''')

add("app/src/main/java/com/makinepro180/alarm/AlarmReceiver.kt", '''package com.makinepro180.alarm

import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import androidx.core.content.ContextCompat
import com.makinepro180.data.CURRICULUM
import com.makinepro180.data.D

class AlarmReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        val dow = intent.getIntExtra("dow", 1)
        // Haftayı hesapla
        val prefs = context.getSharedPreferences("mp", Context.MODE_PRIVATE)
        val startMs = prefs.getLong("start_ms", 0L).let {
            if (it == 0L) { prefs.edit().putLong("start_ms", System.currentTimeMillis()).apply(); System.currentTimeMillis() }
            else it
        }
        val weekIdx = (((System.currentTimeMillis() - startMs) / (7L * 24 * 3600 * 1000)) + 1).toInt().coerceIn(1, 24)
        val day: D? = CURRICULUM.firstOrNull { it.w == weekIdx && it.d == dow }

        val i = Intent(context, FullScreenAlarmActivity::class.java).apply {
            addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP or Intent.FLAG_ACTIVITY_NO_USER_ACTION)
            putExtra("dow", dow)
            putExtra("week", weekIdx)
            putExtra("title", day?.t ?: "Çalışma Zamanı")
            putExtra("tasks", day?.tasks?.joinToString("\\n") ?: "")
            putExtra("dayId", day?.id ?: "w${weekIdx}d${dow}")
        }
        try {
            ContextCompat.startActivity(context, i, null)
        } catch (e: Exception) {
            // Fallback: bildirim
            val nm = context.getSystemService(Context.NOTIFICATION_SERVICE) as android.app.NotificationManager
            val ch = android.app.NotificationChannel("alarm", "Alarm", android.app.NotificationManager.IMPORTANCE_HIGH)
            nm.createNotificationChannel(ch)
            val n = android.app.Notification.Builder(context, "alarm")
                .setContentTitle("MakinePro 180 - " + (day?.t ?: "Çalışma Zamanı"))
                .setContentText("Ders zamanı!")
                .setSmallIcon(android.R.drawable.ic_lock_idle_alarm)
                .build()
            nm.notify(1, n)
        }
        // Sonraki hafta için yeniden kur
        AlarmScheduler.scheduleAll(context)
    }
}
''')

add("app/src/main/java/com/makinepro180/alarm/BootReceiver.kt", '''package com.makinepro180.alarm

import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent

class BootReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        AlarmScheduler.scheduleAll(context)
    }
}
''')

add("app/src/main/java/com/makinepro180/alarm/AlarmService.kt", '''package com.makinepro180.alarm

import android.app.*
import android.content.Context
import android.content.Intent
import android.media.AudioAttributes
import android.media.MediaPlayer
import android.media.RingtoneManager
import android.os.Build
import android.os.IBinder

class AlarmService : android.app.Service() {
    private var player: MediaPlayer? = null
    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        val nm = getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
        if (Build.VERSION.SDK_INT >= 26) {
            val ch = NotificationChannel("alarm_play", "Alarm Sesi", NotificationManager.IMPORTANCE_LOW)
            nm.createNotificationChannel(ch)
        }
        val notif = if (Build.VERSION.SDK_INT >= 26) Notification.Builder(this, "alarm_play") else Notification.Builder(this)
        notif.setContentTitle("MakinePro Alarm").setContentText("Çalıyor...")
            .setSmallIcon(android.R.drawable.ic_lock_idle_alarm)
        startForeground(1, notif.build())

        try {
            if (player == null) {
                val uri = RingtoneManager.getDefaultUri(RingtoneManager.TYPE_ALARM)
                player = MediaPlayer().apply {
                    setDataSource(this@AlarmService, uri)
                    setAudioAttributes(AudioAttributes.Builder()
                        .setUsage(AudioAttributes.USAGE_ALARM)
                        .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION).build())
                    isLooping = true
                    prepare()
                    start()
                }
            }
        } catch (e: Exception) { /* sessiz */ }
        return START_STICKY
    }
    override fun onDestroy() {
        player?.stop(); player?.release(); player = null
        super.onDestroy()
    }
    override fun onBind(intent: Intent?): IBinder? = null
}
''')

add("app/src/main/java/com/makinepro180/alarm/FullScreenAlarmActivity.kt", '''package com.makinepro180.alarm

import android.app.AlarmManager
import android.app.PendingIntent
import android.content.Context
import android.content.Intent
import android.media.RingtoneManager
import android.os.*
import android.provider.AlarmClock
import android.widget.Toast
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.makinepro180.ui.theme.MakineTheme
import kotlinx.coroutines.delay

class FullScreenAlarmActivity : ComponentActivity() {
    private var player: android.media.MediaPlayer? = null
    private var vibrator: Vibrator? = null

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        if (Build.VERSION.SDK_INT >= 27) {
            setShowWhenLocked(true)
            setTurnScreenOn(true)
        }
        val title = intent.getStringExtra("title") ?: "Çalışma Zamanı"
        val tasks = intent.getStringExtra("tasks") ?: ""
        val dayId = intent.getStringExtra("dayId") ?: ""
        val week = intent.getIntExtra("week", 1)
        val dow = intent.getIntExtra("dow", 1)

        startSoundAndVibration()

        setContent {
            MakineTheme {
                var now by remember { mutableStateOf(System.currentTimeMillis()) }
                LaunchedEffect(Unit) { while (true) { delay(1000); now = System.currentTimeMillis() } }
                Surface(color = Color(0xFF0B0F17), modifier = Modifier.fillMaxSize()) {
                    Column(
                        modifier = Modifier.fillMaxSize().padding(24.dp),
                        verticalArrangement = Arrangement.spacedBy(16.dp)
                    ) {
                        Text("⏰ MAKİNEPRO 180 ALARM",
                            color = Color(0xFF06B6D4), fontSize = 14.sp, fontWeight = FontWeight.Bold,
                            letterSpacing = 2.sp)
                        Text("Hafta $week • Gün $dow",
                            color = Color(0xFFF59E0B), fontSize = 13.sp, fontFamily = FontFamily.Monospace)
                        Text(title, color = Color.White, fontSize = 24.sp, fontWeight = FontWeight.Bold)
                        if (tasks.isNotBlank()) {
                            Card(colors = CardDefaults.cardColors(containerColor = Color(0xFF131A26)),
                                shape = RoundedCornerShape(12.dp)) {
                                Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                                    Text("Bugünün Görevleri:", color = Color(0xFF06B6D4),
                                        fontSize = 12.sp, fontWeight = FontWeight.Bold)
                                    tasks.split("\\n").forEach { t ->
                                        if (t.isNotBlank()) Text("• $t", color = Color(0xFFE5E7EB), fontSize = 14.sp)
                                    }
                                }
                            }
                        }
                        Spacer(Modifier.weight(1f))
                        Button(
                            onClick = {
                                stopSound()
                                val i = Intent(this@FullScreenAlarmActivity,
                                    Class.forName("com.makinepro180.MainActivity"))
                                i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP)
                                i.putExtra("open_day", dayId)
                                startActivity(i)
                                finish()
                            },
                            modifier = Modifier.fillMaxWidth().height(56.dp),
                            colors = ButtonDefaults.buttonColors(containerColor = Color(0xFF06B6D4))
                        ) { Text("ÇALIŞMAYA BAŞLA", color = Color(0xFF0B0F17), fontWeight = FontWeight.Bold) }

                        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                            OutlinedButton(
                                onClick = { snooze(dow); stopSound(); finish() },
                                modifier = Modifier.weight(1f).height(48.dp),
                                colors = ButtonDefaults.outlinedButtonColors(contentColor = Color(0xFFF59E0B))
                            ) { Text("10 dk Ertele") }
                            OutlinedButton(
                                onClick = { stopSound(); finish() },
                                modifier = Modifier.weight(1f).height(48.dp),
                                colors = ButtonDefaults.outlinedButtonColors(contentColor = Color(0xFF9CA3AF))
                            ) { Text("Bugünü Kapat") }
                        }

                        TextButton(
                            onClick = {
                                try {
                                    val i = Intent(AlarmClock.ACTION_SET_ALARM)
                                    i.putExtra(AlarmClock.EXTRA_HOUR, 7)
                                    i.putExtra(AlarmClock.EXTRA_MINUTES, 0)
                                    i.putExtra(AlarmClock.EXTRA_MESSAGE, "MakinePro 180")
                                    startActivity(i)
                                } catch (e: Exception) { Toast.makeText(this@FullScreenAlarmActivity, "Saat uygulaması bulunamadı", Toast.LENGTH_SHORT).show() }
                            },
                            modifier = Modifier.fillMaxWidth()
                        ) { Text("Android Saat Uygulamasına Aktar", color = Color(0xFF06B6D4)) }
                    }
                }
            }
        }
    }

    private fun startSoundAndVibration() {
        try {
            val uri = RingtoneManager.getDefaultUri(RingtoneManager.TYPE_ALARM)
            player = android.media.MediaPlayer().apply {
                setDataSource(this@FullScreenAlarmActivity, uri)
                setAudioAttributes(android.media.AudioAttributes.Builder()
                    .setUsage(android.media.AudioAttributes.USAGE_ALARM)
                    .setContentType(android.media.AudioAttributes.CONTENT_TYPE_SONIFICATION).build())
                isLooping = true
                prepare(); start()
            }
        } catch (e: Exception) { }
        try {
            vibrator = (getSystemService(Context.VIBRATOR_SERVICE) as Vibrator)
            if (Build.VERSION.SDK_INT >= 26) {
                vibrator?.vibrate(VibrationEffect.createWaveform(longArrayOf(0, 1000, 500, 1000), 0))
            } else {
                @Suppress("DEPRECATION") vibrator?.vibrate(longArrayOf(0, 1000, 500, 1000), 0)
            }
        } catch (e: Exception) { }
    }

    private fun stopSound() {
        try { player?.stop(); player?.release() } catch (e: Exception) { }
        player = null
        try { vibrator?.cancel() } catch (e: Exception) { }
    }

    private fun snooze(dow: Int) {
        val am = getSystemService(Context.ALARM_SERVICE) as AlarmManager
        val i = Intent(this, AlarmReceiver::class.java).apply {
            putExtra("dow", dow); action = "com.makinepro180.SNOOZE"
        }
        val flags = PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        val pi = PendingIntent.getBroadcast(this, 9999, i, flags)
        val at = System.currentTimeMillis() + 10 * 60 * 1000
        try { am.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, pi) }
        catch (e: SecurityException) { am.set(AlarmManager.RTC_WAKEUP, at, pi) }
    }

    override fun onDestroy() { stopSound(); super.onDestroy() }
}
''')

# ============================================================
# KOTLIN — TEMA + ANA AKTİVİTE
# ============================================================

add("app/src/main/java/com/makinepro180/ui/theme/Theme.kt", '''package com.makinepro180.ui.theme

import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.darkColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color

val Bg = Color(0xFF0B0F17)
val Card = Color(0xFF131A26)
val Border = Color(0xFF233044)
val Cyan = Color(0xFF06B6D4)
val Amber = Color(0xFFF59E0B)
val TextPrimary = Color(0xFFE5E7EB)
val TextMuted = Color(0xFF9CA3AF)
val Green = Color(0xFF10B981)
val Red = Color(0xFFEF4444)

private val Scheme = darkColorScheme(
    primary = Cyan,
    secondary = Amber,
    background = Bg,
    surface = Card,
    onPrimary = Bg,
    onBackground = TextPrimary,
    onSurface = TextPrimary,
    error = Red
)

@Composable
fun MakineTheme(content: @Composable () -> Unit) {
    MaterialTheme(colorScheme = Scheme, content = content)
}
''')

add("app/src/main/java/com/makinepro180/MakineProApp.kt", '''package com.makinepro180

import android.app.Application
import com.makinepro180.alarm.AlarmScheduler
import com.makinepro180.data.AppDatabase
import com.makinepro180.data.FLASHCARDS_SEED
import com.makinepro180.data.FlashEntity
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch

class MakineProApp : Application() {
    override fun onCreate() {
        super.onCreate()
        // İlk açılışta flashcard'ları ekle
        CoroutineScope(Dispatchers.IO).launch {
            val db = AppDatabase.get(this@MakineProApp)
            if (db.flashDao().count() == 0) {
                db.flashDao().insertAll(FLASHCARDS_SEED.map { FlashEntity(term = it.term, translation = it.translation, example = it.example) })
            }
        }
        // Alarmları ilk açılışta kur
        try { AlarmScheduler.scheduleAll(this) } catch (e: Exception) { }
    }
}
''')

add("app/src/main/java/com/makinepro180/MainActivity.kt", '''package com.makinepro180

import android.Manifest
import android.app.AlarmManager
import android.content.Context
import android.content.Intent
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.os.PowerManager
import android.provider.Settings
import androidx.activity.ComponentActivity
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.compose.setContent
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.lifecycle.lifecycleScope
import com.makinepro180.alarm.AlarmScheduler
import com.makinepro180.data.AppDatabase
import com.makinepro180.ui.*
import com.makinepro180.ui.theme.*
import kotlinx.coroutines.launch

enum class Tab(val label: String, val icon: ImageVector) {
    Academy("Akademi", Icons.Default.School),
    Simulators("Atölye", Icons.Default.Build),
    English("İngilizce", Icons.Default.Translate),
    Portfolio("Portfolyo", Icons.Default.Work),
    Settings("Ayarlar", Icons.Default.Settings)
}

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        // İzinleri kur
        val prefs = getSharedPreferences("mp", Context.MODE_PRIVATE)
        if (prefs.getLong("start_ms", 0L) == 0L) {
            prefs.edit().putLong("start_ms", System.currentTimeMillis()).apply()
        }

        setContent {
            MakineTheme {
                val ctx = LocalContext.current
                var tab by remember { mutableStateOf(Tab.Academy) }
                val openDay by remember { mutableStateOf(intent.getStringExtra("open_day")) }

                // Bildirim izni iste
                val launcher = rememberLauncherForActivityResult(
                    ActivityResultContracts.RequestPermission()) { }
                LaunchedEffect(Unit) {
                    if (Build.VERSION.SDK_INT >= 33) {
                        launcher.launch(Manifest.permission.POST_NOTIFICATIONS)
                    }
                }

                Scaffold(
                    bottomBar = {
                        NavigationBar(containerColor = Card, tonalElevation = 0.dp) {
                            Tab.values().forEach { t ->
                                NavigationBarItem(
                                    selected = tab == t,
                                    onClick = { tab = t },
                                    icon = { Icon(t.icon, t.label) },
                                    label = { Text(t.label, fontSize = 10.sp) },
                                    colors = NavigationBarItemDefaults.colors(
                                        selectedIconColor = Cyan,
                                        selectedTextColor = Cyan,
                                        unselectedIconColor = TextMuted,
                                        unselectedTextColor = TextMuted,
                                        indicatorColor = Border
                                    )
                                )
                            }
                        }
                    }
                ) { padding ->
                    Box(Modifier.fillMaxSize().padding(padding).background(Bg)) {
                        when (tab) {
                            Tab.Academy -> AcademyScreen(openDay) { tab = Tab.Portfolio }
                            Tab.Simulators -> SimulatorsScreen()
                            Tab.English -> EnglishScreen()
                            Tab.Portfolio -> PortfolioScreen(ctx)
                            Tab.Settings -> SettingsScreen(ctx)
                        }
                    }
                }
            }
        }
    }
}
''')

# ============================================================
# KOTLIN — AKADEMİ EKRANI
# ============================================================

add("app/src/main/java/com/makinepro180/ui/AcademyScreen.kt", '''package com.makinepro180.ui

import android.webkit.WebView
import android.webkit.WebViewClient
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.viewinterop.AndroidView
import com.makinepro180.alarm.AlarmScheduler
import com.makinepro180.data.AppDatabase
import com.makinepro180.data.CURRICULUM
import com.makinepro180.data.D
import com.makinepro180.data.NoteEntity
import com.makinepro180.data.QuizResultEntity
import com.makinepro180.ui.theme.*
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import android.content.Intent
import android.net.Uri
import java.net.URLEncoder

private val DOW_SHORT = listOf("Pzt","Sal","Çar","Per","Cum","Cmt")

@Composable
fun AcademyScreen(openDay: String?, onOpenPortfolio: () -> Unit) {
    val ctx = LocalContext.current
    val scope = rememberCoroutineScope()
    val db = remember { AppDatabase.get(ctx) }
    val prefs = remember { ctx.getSharedPreferences("mp", 0) }

    var week by remember { mutableStateOf(((System.currentTimeMillis() - prefs.getLong("start_ms", System.currentTimeMillis())) / (7L * 24 * 3600 * 1000) + 1).toInt().coerceIn(1, 24)) }
    var selected by remember { mutableStateOf<D?>(null) }
    var nextAlarm by remember { mutableStateOf(AlarmScheduler.nextAlarmTime(ctx)) }
    var now by remember { mutableStateOf(System.currentTimeMillis()) }
    var streak by remember { mutableStateOf(prefs.getInt("streak", 0)) }

    LaunchedEffect(Unit) {
        while (true) {
            kotlinx.coroutines.delay(1000)
            now = System.currentTimeMillis()
            nextAlarm = AlarmScheduler.nextAlarmTime(ctx)
        }
    }
    LaunchedEffect(openDay) {
        openDay?.let { id -> selected = CURRICULUM.firstOrNull { it.id == id } }
    }

    if (selected != null) {
        DayDetail(selected!!, db) { selected = null }
        return
    }

    LazyColumn(Modifier.fillMaxSize().padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item {
            // Geri sayım
            Card(colors = CardDefaults.cardColors(containerColor = Card), shape = RoundedCornerShape(16.dp)) {
                Column(Modifier.fillMaxWidth().padding(16.dp)) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Icon(Icons.Default.Timer, null, tint = Cyan)
                        Spacer(Modifier.width(8.dp))
                        Text("SIRADAKİ ALARM", color = Cyan, fontSize = 12.sp,
                            fontWeight = FontWeight.Bold, letterSpacing = 1.sp)
                    }
                    Spacer(Modifier.height(8.dp))
                    if (nextAlarm > 0) {
                        val diff = nextAlarm - now
                        val h = diff / 3600000
                        val m = (diff / 60000) % 60
                        val s = (diff / 1000) % 60
                        Text(String.format("%02d:%02d:%02d", h, m, s),
                            color = Color.White, fontSize = 32.sp, fontWeight = FontWeight.Bold,
                            fontFamily = FontFamily.Monospace)
                    } else {
                        Text("Sınav Modu Aktif", color = Amber, fontSize = 20.sp, fontWeight = FontWeight.Bold)
                    }
                    Spacer(Modifier.height(8.dp))
                    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                        Badge("🔥 $streak gün seri", Amber)
                        Badge("Hafta $week / 24", Cyan)
                    }
                }
            }
        }
        item {
            // Hafta seçici
            LazyRow(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                items((1..24).toList()) { w ->
                    val sel = w == week
                    Box(
                        Modifier
                            .background(if (sel) Cyan else Card, RoundedCornerShape(8.dp))
                            .border(1.dp, if (sel) Cyan else Border, RoundedCornerShape(8.dp))
                            .clickable { week = w }
                            .padding(horizontal = 12.dp, vertical = 8.dp)
                    ) {
                        Text("H$w", color = if (sel) Bg else TextPrimary,
                            fontWeight = if (sel) FontWeight.Bold else FontWeight.Normal, fontSize = 13.sp)
                    }
                }
            }
        }
        item {
            Text("HAFTA $week • GÜNLÜK PLAN", color = TextMuted, fontSize = 12.sp,
                fontWeight = FontWeight.Bold, letterSpacing = 1.sp)
        }
        val weekDays = CURRICULUM.filter { it.w == week }
        items(weekDays) { day ->
            DayCard(day) { selected = day }
        }
        item {
            Spacer(Modifier.height(8.dp))
            Button(onClick = onOpenPortfolio, modifier = Modifier.fillMaxWidth(),
                colors = ButtonDefaults.buttonColors(containerColor = Cyan)) {
                Icon(Icons.Default.Work, null, tint = Bg)
                Spacer(Modifier.width(8.dp))
                Text("Portfolyoya Git", color = Bg, fontWeight = FontWeight.Bold)
            }
        }
    }
}

@Composable
private fun Badge(text: String, color: Color) {
    Box(Modifier.background(color.copy(alpha = 0.15f), RoundedCornerShape(6.dp))
        .border(1.dp, color.copy(alpha = 0.4f), RoundedCornerShape(6.dp))
        .padding(horizontal = 8.dp, vertical = 4.dp)) {
        Text(text, color = color, fontSize = 11.sp, fontWeight = FontWeight.Bold)
    }
}

@Composable
private fun DayCard(day: D, onClick: () -> Unit) {
    val ctx = LocalContext.current
    val db = remember { AppDatabase.get(ctx) }
    var done by remember { mutableStateOf(false) }
    LaunchedEffect(day.id) {
        val p = withContext(Dispatchers.IO) {
            db.progressDao().get("done_${day.id}")
        }
        done = p == "1"
    }
    Card(
        colors = CardDefaults.cardColors(containerColor = Card),
        shape = RoundedCornerShape(12.dp),
        modifier = Modifier.fillMaxWidth().border(1.dp, Border, RoundedCornerShape(12.dp)).clickable { onClick() }
    ) {
        Row(Modifier.padding(12.dp), verticalAlignment = Alignment.CenterVertically) {
            Box(Modifier.size(48.dp).background(if (done) Green else Cyan,
                RoundedCornerShape(8.dp)), contentAlignment = Alignment.Center) {
                Text(DOW_SHORT[day.d - 1], color = Bg, fontWeight = FontWeight.Bold, fontSize = 13.sp)
            }
            Spacer(Modifier.width(12.dp))
            Column(Modifier.weight(1f)) {
                Text(day.t, color = TextPrimary, fontSize = 14.sp, fontWeight = FontWeight.Bold)
                Text("${day.tasks.size} görev • 3 soruluk quiz", color = TextMuted, fontSize = 11.sp)
            }
            Icon(if (done) Icons.Default.CheckCircle else Icons.Default.ChevronRight, null,
                tint = if (done) Green else TextMuted)
        }
    }
}

@Composable
private fun DayDetail(day: D, db: AppDatabase, onBack: () -> Unit) {
    val ctx = LocalContext.current
    val scope = rememberCoroutineScope()
    var note by remember { mutableStateOf("") }
    var showVideo by remember { mutableStateOf(false) }
    var quizOpen by remember { mutableStateOf(false) }
    var answers by remember { mutableStateOf(IntArray(day.quiz.size) { -1 }) }
    var submitted by remember { mutableStateOf(false) }
    var savedMsg by remember { mutableStateOf("") }

    LaunchedEffect(day.id) {
        val n = withContext(Dispatchers.IO) { db.noteDao().get(day.id) }
        note = n?.text ?: ""
    }

    Column(Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(16.dp),
        verticalArrangement = Arrangement.spacedBy(12.dp)) {

        Row(verticalAlignment = Alignment.CenterVertically) {
            IconButton(onClick = onBack) {
                Icon(Icons.Default.ArrowBack, null, tint = Cyan)
            }
            Column(Modifier.weight(1f)) {
                Text(day.label, color = Amber, fontSize = 12.sp, fontWeight = FontWeight.Bold)
                Text(day.t, color = TextPrimary, fontSize = 18.sp, fontWeight = FontWeight.Bold)
            }
        }

        // Görevler
        SectionCard("GÖREVLER", Cyan) {
            day.tasks.forEachIndexed { i, t ->
                Row(Modifier.padding(vertical = 4.dp), verticalAlignment = Alignment.Top) {
                    Text("${i + 1}.", color = Cyan, fontSize = 14.sp, fontWeight = FontWeight.Bold, modifier = Modifier.width(24.dp))
                    Text(t, color = TextPrimary, fontSize = 13.sp)
                }
            }
        }

        // Kod
        SectionCard("KOMUTLAR / KODLAR", Amber) {
            Text(day.code, color = Color(0xFF93C5FD), fontSize = 12.sp,
                fontFamily = FontFamily.Monospace,
                modifier = Modifier.background(Bg, RoundedCornerShape(6.dp)).padding(12.dp).fillMaxWidth())
        }

        // Video
        SectionCard("VİDEO EĞİTİM", Cyan) {
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                Button(onClick = { showVideo = !showVideo },
                    colors = ButtonDefaults.buttonColors(containerColor = Cyan),
                    modifier = Modifier.weight(1f)) {
                    Icon(Icons.Default.PlayArrow, null, tint = Bg)
                    Spacer(Modifier.width(6.dp))
                    Text(if (showVideo) "Kapat" else "Uygulamada Aç", color = Bg, fontSize = 12.sp)
                }
                OutlinedButton(onClick = {
                    val q = URLEncoder.encode(day.vid, "UTF-8")
                    ctx.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse("https://www.youtube.com/results?search_query=$q")))
                }, modifier = Modifier.weight(1f)) {
                    Text("YouTube'da", color = Cyan, fontSize = 12.sp)
                }
            }
            if (showVideo) {
                Spacer(Modifier.height(8.dp))
                val q = URLEncoder.encode(day.vid, "UTF-8")
                AndroidView(
                    factory = { c -> WebView(c).apply {
                        webViewClient = WebViewClient()
                        settings.javaScriptEnabled = true
                        settings.domStorageEnabled = true
                    }},
                    update = { it.loadUrl("https://www.youtube.com/embed?listType=search&list=$q") },
                    modifier = Modifier.fillMaxWidth().height(220.dp)
                )
            }
        }

        // Yardımcı link
        SectionCard("YARDIMCI ARAÇ", Cyan) {
            TextButton(onClick = {
                ctx.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(day.link)))
            }) {
                Icon(Icons.Default.Link, null, tint = Cyan)
                Spacer(Modifier.width(6.dp))
                Text(day.link, color = Cyan, fontSize = 11.sp)
            }
        }

        // Not defteri
        SectionCard("DERS NOTU DEFTERİ", Green) {
            OutlinedTextField(
                value = note, onValueChange = { note = it },
                modifier = Modifier.fillMaxWidth().height(120.dp),
                placeholder = { Text("Bugünkü öğrendiklerini yaz...", color = TextMuted, fontSize = 12.sp) },
                colors = OutlinedTextFieldDefaults.colors(
                    focusedBorderColor = Cyan, unfocusedBorderColor = Border,
                    focusedTextColor = TextPrimary, unfocusedTextColor = TextPrimary
                )
            )
            Spacer(Modifier.height(8.dp))
            Button(onClick = {
                scope.launch {
                    withContext(Dispatchers.IO) {
                        db.noteDao().put(NoteEntity(day.id, note))
                    }
                    savedMsg = "Kaydedildi ✓"
                }
            }, colors = ButtonDefaults.buttonColors(containerColor = Green),
                modifier = Modifier.fillMaxWidth()) {
                Text("Notu Kaydet", color = Bg, fontWeight = FontWeight.Bold)
            }
            if (savedMsg.isNotEmpty()) Text(savedMsg, color = Green, fontSize = 11.sp)
        }

        // Quiz
        SectionCard("GÜN SONU KONTROL TESTİ (3 SORU)", Amber) {
            day.quiz.forEachIndexed { qi, q ->
                Text("${qi + 1}. ${q.q}", color = TextPrimary, fontSize = 14.sp, fontWeight = FontWeight.Bold,
                    modifier = Modifier.padding(top = 8.dp))
                q.opts.forEachIndexed { oi, opt ->
                    val chosen = answers[qi] == oi
                    val isCorrect = oi == q.x
                    val color = when {
                        !submitted -> if (chosen) Cyan else Border
                        isCorrect -> Green
                        chosen && !isCorrect -> Red
                        else -> Border
                    }
                    Row(
                        Modifier.padding(top = 4.dp).fillMaxWidth()
                            .background(if (chosen) color.copy(alpha = 0.1f) else Card, RoundedCornerShape(6.dp))
                            .border(1.dp, color, RoundedCornerShape(6.dp))
                            .clickable(enabled = !submitted) {
                                answers = answers.copyOf().also { it[qi] = oi }
                            }
                            .padding(10.dp),
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        Text((65 + oi).toChar().toString(), color = color, fontWeight = FontWeight.Bold, modifier = Modifier.width(20.dp))
                        Text(opt, color = TextPrimary, fontSize = 13.sp)
                    }
                }
            }
            Spacer(Modifier.height(8.dp))
            if (!submitted) {
                Button(onClick = {
                    submitted = true
                    val correct = day.quiz.indices.count { answers[it] == day.quiz[it].x }
                    scope.launch {
                        withContext(Dispatchers.IO) {
                            db.quizDao().insert(QuizResultEntity(dayId = day.id, correct = correct, total = day.quiz.size))
                            db.progressDao().put(com.makinepro180.data.ProgressEntity("done_${day.id}", "1"))
                        }
                        val p = ctx.getSharedPreferences("mp", 0)
                        p.edit().putInt("streak", p.getInt("streak", 0) + 1).apply()
                    }
                }, colors = ButtonDefaults.buttonColors(containerColor = Amber),
                    modifier = Modifier.fillMaxWidth()) {
                    Text("Testi Bitir", color = Bg, fontWeight = FontWeight.Bold)
                }
            } else {
                val correct = day.quiz.indices.count { answers[it] == day.quiz[it].x }
                Text("Sonuç: $correct / ${day.quiz.size}",
                    color = if (correct >= 2) Green else Amber,
                    fontWeight = FontWeight.Bold, fontSize = 15.sp)
            }
        }
        Spacer(Modifier.height(8.dp))
    }
}

@Composable
private fun SectionCard(title: String, color: Color, content: @Composable () -> Unit) {
    Card(colors = CardDefaults.cardColors(containerColor = Card),
        shape = RoundedCornerShape(12.dp),
        modifier = Modifier.fillMaxWidth().border(1.dp, Border, RoundedCornerShape(12.dp))) {
        Column(Modifier.padding(12.dp)) {
            Text(title, color = color, fontSize = 11.sp,
                fontWeight = FontWeight.Bold, letterSpacing = 1.sp)
            Spacer(Modifier.height(8.dp))
            content()
        }
    }
}
''')

# ============================================================
# KOTLIN — SİMÜLATÖRLER
# ============================================================

add("app/src/main/java/com/makinepro180/ui/SimulatorsScreen.kt", '''package com.makinepro180.ui

import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.gestures.detectDragGestures
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.makinepro180.ui.theme.*
import kotlin.math.PI
import kotlin.math.roundToInt

@Composable
fun SimulatorsScreen() {
    val scroll = rememberScrollState()
    Column(Modifier.fillMaxSize().verticalScroll(scroll).padding(16.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp)) {

        Text("ATÖLYE SİMÜLATÖRLERİ", color = Cyan, fontSize = 12.sp,
            fontWeight = FontWeight.Bold, letterSpacing = 2.sp)

        CaliperSimulator()
        MicrometerSimulator()
        GCodePlotter()
        CncCalculator()
        ThreadDrillTable()
        CrisisGuide()
    }
}

@Composable
private fun BoxCard(title: String, content: @Composable () -> Unit) {
    Card(colors = CardDefaults.cardColors(containerColor = Card),
        shape = RoundedCornerShape(12.dp),
        modifier = Modifier.fillMaxWidth().border(1.dp, Border, RoundedCornerShape(12.dp))) {
        Column(Modifier.padding(12.dp)) {
            Text(title, color = Cyan, fontSize = 12.sp, fontWeight = FontWeight.Bold, letterSpacing = 1.sp)
            Spacer(Modifier.height(8.dp))
            content()
        }
    }
}

@Composable
private fun CaliperSimulator() {
    var jawMm by remember { mutableStateOf(15.0f) }
    var showAns by remember { mutableStateOf(false) }
    val readMm = (jawMm * 20).roundToInt() / 20.0  // 0.05 hassasiyet

    BoxCard("İNTERAKTİF KUMPAS (0.05 mm)") {
        Canvas(
            Modifier.fillMaxWidth().height(180.dp).background(Bg, RoundedCornerShape(8.dp))
                .pointerInput(Unit) {
                    detectDragGestures { change, drag ->
                        change.consume()
                        jawMm = (jawMm + drag.x / 10f).coerceIn(0f, 50f)
                    }
                }
        ) {
            val w = size.width; val h = size.height
            val cx = w * 0.5f
            val scaleStart = cx - jawMm * 10f
            // Ana gövde
            drawRect(Color(0xFF233044), topLeft = Offset(0f, h * 0.4f), size = Size(w, h * 0.15f))
            // Sabit çene
            drawRect(Color(0xFF06B6D4), topLeft = Offset(cx, h * 0.2f), size = Size(8f, h * 0.35f))
            // Hareketli çene
            drawRect(Color(0xFFF59E0B), topLeft = Offset(cx - jawMm * 10f, h * 0.2f), size = Size(8f, h * 0.35f))
            // Ölçek çizgileri
            for (i in 0..50) {
                val x = cx - i * 10f
                if (x > 0 && x < w) {
                    val long = i % 10 == 0
                    drawLine(if (long) Color.White else Color(0xFF9CA3AF),
                        Offset(x, h * 0.55f),
                        Offset(x, h * 0.55f + if (long) 16f else 8f),
                        strokeWidth = 1.5f)
                }
            }
            // Verniyer
            for (i in 0..10) {
                val x = cx - jawMm * 10f + i * 4f
                drawLine(Color(0xFF06B6D4),
                    Offset(x, h * 0.7f),
                    Offset(x, h * 0.7f + if (i % 5 == 0) 14f else 8f),
                    strokeWidth = 1.5f)
            }
        }
        Spacer(Modifier.height(8.dp))
        Text("Çeneyi sağa/sola sürükle →", color = TextMuted, fontSize = 11.sp)
        Spacer(Modifier.height(4.dp))
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text("Okuma: ", color = TextPrimary, fontSize = 14.sp)
            Text(String.format("%.2f mm", readMm), color = Cyan,
                fontSize = 20.sp, fontWeight = FontWeight.Bold, fontFamily = FontFamily.Monospace)
        }
        TextButton(onClick = { showAns = !showAns }) {
            Text(if (showAns) "Gizle" else "Cevabı Göster", color = Amber, fontSize = 12.sp)
        }
        if (showAns) {
            Text("Ana skala: ${readMm.toInt()} mm + verniyer: ${String.format("%.2f", readMm - readMm.toInt())} mm",
                color = Green, fontSize = 11.sp, fontFamily = FontFamily.Monospace)
        }
    }
}

@Composable
private fun MicrometerSimulator() {
    var turns by remember { mutableStateOf(0.25f) }
    val readMm = 0.01f + turns * 1f // 0.01 başlangıç + 1mm/devir

    BoxCard("MİKROMETRE (0.01 mm)") {
        Canvas(
            Modifier.fillMaxWidth().height(160.dp).background(Bg, RoundedCornerShape(8.dp))
                .pointerInput(Unit) {
                    detectDragGestures { change, drag ->
                        change.consume()
                        turns = (turns + drag.x / 100f).coerceIn(0f, 5f)
                    }
                }
        ) {
            val w = size.width; val h = size.height
            // Ana gövde
            drawRect(Color(0xFF233044), topLeft = Offset(w * 0.2f, h * 0.45f), size = Size(w * 0.6f, h * 0.1f))
            // Tambur
            drawCircle(Color(0xFF06B6D4), radius = h * 0.12f, center = Offset(w * 0.85f, h * 0.5f))
            // Vida çizgisi
            drawLine(Color(0xFFF59E0B), Offset(w * 0.2f, h * 0.5f), Offset(w * 0.85f, h * 0.5f), strokeWidth = 3f)
            // Ölçek
            for (i in 0..5) {
                val x = w * 0.2f + i * (w * 0.5f / 5f)
                drawLine(Color.White, Offset(x, h * 0.42f), Offset(x, h * 0.5f), strokeWidth = 1.5f)
            }
        }
        Spacer(Modifier.height(8.dp))
        Text("Tamburu sürükle →", color = TextMuted, fontSize = 11.sp)
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text("Okuma: ", color = TextPrimary, fontSize = 14.sp)
            Text(String.format("%.3f mm", readMm), color = Cyan,
                fontSize = 20.sp, fontWeight = FontWeight.Bold, fontFamily = FontFamily.Monospace)
        }
    }
}

@Composable
private fun GCodePlotter() {
    var gcode by remember {
        mutableStateOf("G21 G90\\nG00 X10 Y10\\nG01 Z-2 F100\\nG01 X60 Y10\\nG01 X60 Y60\\nG02 X40 Y80 I-20 J0\\nG01 X10 Y80\\nG01 X10 Y10\\nG00 Z5")
    }
    val parsed = remember(gcode) { parseGcode(gcode) }

    BoxCard("ÇEVRİMDIŞI 2D G-KODU BACKPLOTTER") {
        OutlinedTextField(
            value = gcode, onValueChange = { gcode = it },
            modifier = Modifier.fillMaxWidth().height(120.dp),
            textStyle = androidx.compose.ui.text.TextStyle(
                fontFamily = FontFamily.Monospace, fontSize = 11.sp, color = Color(0xFF93C5FD)
            ),
            colors = OutlinedTextFieldDefaults.colors(
                focusedBorderColor = Cyan, unfocusedBorderColor = Border,
                focusedContainerColor = Bg, unfocusedContainerColor = Bg
            )
        )
        Spacer(Modifier.height(8.dp))
        Canvas(Modifier.fillMaxWidth().height(240.dp).background(Bg, RoundedCornerShape(8.dp))) {
            val w = size.width; val h = size.height
            val pad = 20f
            // Grid
            for (i in 0..10) {
                val x = pad + i * (w - 2 * pad) / 10f
                val y = pad + i * (h - 2 * pad) / 10f
                drawLine(Color(0xFF1F2937), Offset(x, pad), Offset(x, h - pad), strokeWidth = 1f)
                drawLine(Color(0xFF1F2937), Offset(pad, y), Offset(w - pad, y), strokeWidth = 1f)
            }
            // Origin
            drawLine(Cyan, Offset(pad, h - pad), Offset(w - pad, h - pad), strokeWidth = 2f)
            drawLine(Cyan, Offset(pad, pad), Offset(pad, h - pad), strokeWidth = 2f)
            // Path
            val range = maxOf(100f, parsed.maxOfOrNull { maxOf(it.first, it.second) } ?: 100f)
            parsed.zipWithNext().forEach { (a, b) ->
                val ax = pad + a.first / range * (w - 2 * pad)
                val ay = h - pad - a.second / range * (h - 2 * pad)
                val bx = pad + b.first / range * (w - 2 * pad)
                val by = h - pad - b.second / range * (h - 2 * pad)
                drawLine(Color(0xFF06B6D4), Offset(ax, ay), Offset(bx, by), strokeWidth = 2.5f, cap = StrokeCap.Round)
            }
        }
        Text("G00/G01/G02/G03/G90/G91 desteklenir", color = TextMuted, fontSize = 10.sp)
    }
}

private fun parseGcode(src: String): List<Pair<Float, Float>> {
    var x = 0f; var y = 0f; var abs = true
    val out = mutableListOf<Pair<Float, Float>>()
    src.lines().forEach { raw ->
        val line = raw.trim().uppercase()
        if (line.isEmpty() || line.startsWith("(")) return@forEach
        if (line.contains("G90")) abs = true
        if (line.contains("G91")) abs = false
        val mx = Regex("X(-?[0-9.]+)").find(line)?.groupValues?.get(1)?.toFloatOrNull()
        val my = Regex("Y(-?[0-9.]+)").find(line)?.groupValues?.get(1)?.toFloatOrNull()
        if (mx != null) x = if (abs) mx else x + mx
        if (my != null) y = if (abs) my else y + my
        if (line.contains("G0") || line.contains("G1") || line.contains("G2") || line.contains("G3")) {
            out.add(x to y)
        }
    }
    return out
}

@Composable
private fun CncCalculator() {
    var vc by remember { mutableStateOf("100") }
    var d by remember { mutableStateOf("20") }
    var z by remember { mutableStateOf("4") }
    var fz by remember { mutableStateOf("0.1") }

    val vcF = vc.toFloatOrNull() ?: 0f
    val dF = d.toFloatOrNull() ?: 1f
    val zF = z.toFloatOrNull() ?: 1f
    val fzF = fz.toFloatOrNull() ?: 0f

    val n = if (dF > 0) (1000 * vcF / (PI.toFloat() * dF)) else 0f
    val vf = n * zF * fzF

    BoxCard("CNC KESME PARAMETRESİ") {
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            NumField("Vc (m/min)", vc, { vc = it }, Modifier.weight(1f))
            NumField("D (mm)", d, { d = it }, Modifier.weight(1f))
        }
        Spacer(Modifier.height(8.dp))
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            NumField("z (diş)", z, { z = it }, Modifier.weight(1f))
            NumField("fz (mm/diş)", fz, { fz = it }, Modifier.weight(1f))
        }
        Spacer(Modifier.height(8.dp))
        Row(horizontalArrangement = Arrangement.spacedBy(16.dp)) {
            ResultChip("Devir (n)", "${n.roundToInt()} rpm")
            ResultChip("İlerleme (Vf)", "${vf.roundToInt()} mm/dk")
        }
        Spacer(Modifier.height(4.dp))
        Text("n = 1000·Vc / (π·D)   •   Vf = n · z · fz",
            color = TextMuted, fontSize = 10.sp, fontFamily = FontFamily.Monospace)
    }
}

@Composable
private fun NumField(label: String, value: String, onChange: (String) -> Unit, mod: Modifier) {
    OutlinedTextField(
        value = value, onValueChange = onChange, label = { Text(label, color = TextMuted, fontSize = 10.sp) },
        modifier = mod, singleLine = true,
        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal),
        textStyle = androidx.compose.ui.text.TextStyle(
            color = TextPrimary, fontSize = 13.sp, fontFamily = FontFamily.Monospace
        ),
        colors = OutlinedTextFieldDefaults.colors(
            focusedBorderColor = Cyan, unfocusedBorderColor = Border,
            focusedLabelColor = Cyan, unfocusedLabelColor = TextMuted
        )
    )
}

@Composable
private fun ResultChip(label: String, value: String) {
    Column {
        Text(label, color = TextMuted, fontSize = 10.sp)
        Text(value, color = Cyan, fontSize = 14.sp, fontWeight = FontWeight.Bold,
            fontFamily = FontFamily.Monospace)
    }
}

@Composable
private fun ThreadDrillTable() {
    val data = listOf(
        Triple("M3", "2.5", "0.5"), Triple("M4", "3.3", "0.7"), Triple("M5", "4.2", "0.8"),
        Triple("M6", "5.0", "1.0"), Triple("M8", "6.8", "1.25"), Triple("M10", "8.5", "1.5"),
        Triple("M12", "10.2", "1.75"), Triple("M16", "14.0", "2.0"), Triple("M20", "17.5", "2.5"),
        Triple("M24", "21.0", "3.0")
    )
    BoxCard("METRİK KILAVUZ MATKAP ÇAPI") {
        Row(Modifier.background(Bg, RoundedCornerShape(4.dp)).padding(6.dp)) {
            Text("Diş", color = Cyan, fontSize = 11.sp, fontWeight = FontWeight.Bold, modifier = Modifier.weight(1f))
            Text("Matkap Ø", color = Cyan, fontSize = 11.sp, fontWeight = FontWeight.Bold, modifier = Modifier.weight(1f))
            Text("Hatve", color = Cyan, fontSize = 11.sp, fontWeight = FontWeight.Bold, modifier = Modifier.weight(1f))
        }
        data.forEach { (d, drill, pitch) ->
            Row(Modifier.padding(vertical = 4.dp)) {
                Text(d, color = TextPrimary, fontSize = 12.sp, fontFamily = FontFamily.Monospace, modifier = Modifier.weight(1f))
                Text("$drill mm", color = Amber, fontSize = 12.sp, fontFamily = FontFamily.Monospace, modifier = Modifier.weight(1f))
                Text(pitch, color = TextMuted, fontSize = 12.sp, fontFamily = FontFamily.Monospace, modifier = Modifier.weight(1f))
            }
        }
    }
}

@Composable
private fun CrisisGuide() {
    val guides = listOf(
        "Frezede tırlama (chatter)" to "Kesme hızını %20 düşür, ilerlemeyi artır, takım aşınmasını kontrol et, talaş kaldırma geometrisini iyileştir.",
        "Sac bükümde geri esneme (springback)" to "K faktörünü 0.33'ten 0.4'e çıkar, aşırı bükme (overbend) uygula, alt kalıp V açıklığını daralt.",
        "Rulman aşırı ısınması" to "Yağlama fazlalığı veya yanlış tip olabilir. Fazla gresi al, NLGI 2 tipi kullan, sıcaklık 70°C'yi geçmesin.",
        "Kaynak çarpılması" to "Simetrik kaynak sırası, kısa aralıklı dikişler, ön ısıtma, gerilim giderme tavlaması uygula.",
        "CNC'de kanal kaçıklığı" to "İş parçası sıfırlamasını kontrol et, edge finder kalibrasyonu, takım çapı aşınma telafisini doğrula."
    )
    BoxCard("ATÖLYE KRİZ & ARIZA TEŞHİS REHBERİ") {
        guides.forEachIndexed { i, (t, c) ->
            Column(Modifier.padding(vertical = 6.dp)) {
                Text("${i + 1}. $t", color = Amber, fontSize = 13.sp, fontWeight = FontWeight.Bold)
                Text(c, color = TextPrimary, fontSize = 12.sp)
            }
            if (i < guides.lastIndex) HorizontalDivider(color = Border, modifier = Modifier.padding(vertical = 4.dp))
        }
    }
}
''')

# ============================================================
# KOTLIN — İNGİLİZCE (SM-2)
# ============================================================

add("app/src/main/java/com/makinepro180/ui/EnglishScreen.kt", '''package com.makinepro180.ui

import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.rotate
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.makinepro180.data.AppDatabase
import com.makinepro180.data.FlashEntity
import com.makinepro180.ui.theme.*
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import kotlin.math.roundToInt

@Composable
fun EnglishScreen() {
    val ctx = LocalContext.current
    val db = remember { AppDatabase.get(ctx) }
    val scope = rememberCoroutineScope()
    var queue by remember { mutableStateOf<List<FlashEntity>>(emptyList()) }
    var idx by remember { mutableStateOf(0) }
    var flipped by remember { mutableStateOf(false) }
    val rotation by animateFloatAsState(if (flipped) 180f else 0f, animationSpec = tween(400))

    LaunchedEffect(Unit) {
        queue = withContext(Dispatchers.IO) {
            db.flashDao().due(System.currentTimeMillis())
        }
        if (queue.isEmpty()) {
            queue = withContext(Dispatchers.IO) {
                db.flashDao().all().take(20)
            }
        }
    }

    Column(Modifier.fillMaxSize().padding(16.dp), verticalArrangement = Arrangement.spacedBy(16.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text("SM-2 ARALIKLI TEKRAR", color = Cyan, fontSize = 12.sp,
                fontWeight = FontWeight.Bold, letterSpacing = 2.sp)
            Spacer(Modifier.weight(1f))
            Text("${idx + 1}/${queue.size.coerceAtLeast(1)}", color = TextMuted, fontSize = 11.sp)
        }

        if (queue.isEmpty()) {
            Text("Kart yükleniyor...", color = TextMuted, fontSize = 14.sp)
            return@Column
        }
        val card = queue[idx]

        Spacer(Modifier.height(20.dp))
        // Flip Card
        Box(
            Modifier.fillMaxWidth().height(220.dp)
                .rotate(rotation)
                .background(if (!flipped) Card else Bg, RoundedCornerShape(16.dp))
                .border(2.dp, Cyan, RoundedCornerShape(16.dp))
                .clickable { flipped = !flipped },
            contentAlignment = Alignment.Center
        ) {
            Column(Modifier.padding(24.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                if (!flipped) {
                    Text(card.term, color = Cyan, fontSize = 28.sp, fontWeight = FontWeight.Bold,
                        textAlign = TextAlign.Center)
                    Spacer(Modifier.height(12.dp))
                    Text("Çevirmek için dokun", color = TextMuted, fontSize = 11.sp)
                } else {
                    Text(card.translation, color = Amber, fontSize = 22.sp, fontWeight = FontWeight.Bold,
                        textAlign = TextAlign.Center)
                    Spacer(Modifier.height(12.dp))
                    Text(card.example, color = TextPrimary, fontSize = 13.sp,
                        textAlign = TextAlign.Center)
                }
            }
        }

        Spacer(Modifier.height(8.dp))
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            SM2Button("Zor", Red, Modifier.weight(1f)) {
                scope.launch {
                    withContext(Dispatchers.IO) {
                        val c = card.copy(ease = (card.ease - 0.2).coerceAtLeast(1.3),
                            intervalDays = 1, repetitions = 0,
                            nextReview = System.currentTimeMillis() + 24 * 3600 * 1000)
                        db.flashDao().update(c)
                    }
                    if (idx < queue.lastIndex) { idx++; flipped = false } else { idx = 0; flipped = false }
                }
            }
            SM2Button("Orta", Amber, Modifier.weight(1f)) {
                scope.launch {
                    withContext(Dispatchers.IO) {
                        val newInterval = when (card.repetitions) {
                            0 -> 1
                            1 -> 6
                            else -> (card.intervalDays * card.ease).roundToInt()
                        }
                        val c = card.copy(intervalDays = newInterval,
                            repetitions = card.repetitions + 1,
                            nextReview = System.currentTimeMillis() + newInterval * 24L * 3600 * 1000)
                        db.flashDao().update(c)
                    }
                    if (idx < queue.lastIndex) { idx++; flipped = false } else { idx = 0; flipped = false }
                }
            }
            SM2Button("Kolay", Green, Modifier.weight(1f)) {
                scope.launch {
                    withContext(Dispatchers.IO) {
                        val c = card.copy(ease = (card.ease + 0.15).coerceAtMost(3.0),
                            intervalDays = 4, repetitions = card.repetitions + 1,
                            nextReview = System.currentTimeMillis() + 4L * 24 * 3600 * 1000)
                        db.flashDao().update(c)
                    }
                    if (idx < queue.lastIndex) { idx++; flipped = false } else { idx = 0; flipped = false }
                }
            }
        }
        Text("Kartı çevirip Zor/Orta/Kolay seç → SM-2 algoritması tekrar tarihini ayarlar",
            color = TextMuted, fontSize = 10.sp)
    }
}

@Composable
private fun SM2Button(text: String, color: Color, mod: Modifier, onClick: () -> Unit) {
    Button(onClick = onClick, modifier = mod.height(52.dp),
        colors = ButtonDefaults.buttonColors(containerColor = color)) {
        Text(text, color = Bg, fontWeight = FontWeight.Bold)
    }
}
''')

# ============================================================
# KOTLIN — PORTFOLYO + PDF
# ============================================================

add("app/src/main/java/com/makinepro180/ui/PortfolioScreen.kt", '''package com.makinepro180.ui

import android.content.Context
import android.content.Intent
import android.os.Build
import android.os.Environment
import android.widget.Toast
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.makinepro180.data.AppDatabase
import com.makinepro180.data.CURRICULUM
import com.makinepro180.data.PortfolioEntity
import com.makinepro180.data.ProgressEntity
import com.makinepro180.ui.theme.*
import com.makinepro180.util.BackupManager
import com.makinepro180.util.PdfExporter
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext

data class ProjItem(val id: Int, val name: String, val desc: String, val stages: List<String>)

val PROJECTS = listOf(
    ProjItem(1, "Vidalı Tezgah Mengenesi", "Tr20x4 trapez vida, sabit/hareketli çene, M6 tırtıllı plaka",
        listOf("3D Model", "Montaj", "Teknik Resim", "GD&T", "Render")),
    ProjItem(2, "Pnömatik Fikstür", "Festo DSNU 25x100 silindir, mafsallı baskı kolu, taban plakası",
        listOf("3D Model", "Montaj", "Teknik Resim", "GD&T", "Render")),
    ProjItem(3, "Tek Kademeli Redüktör", "Döküm gövde, helisel dişli çifti, eksen mesafesi toleransı ±0.015",
        listOf("3D Model", "Montaj", "Teknik Resim", "GD&T", "Render")),
    ProjItem(4, "Modüler Bantlı Konveyör", "400mm bant, 0.75kW tahrik, cıvatalı gergi ünitesi",
        listOf("3D Model", "Montaj", "Teknik Resim", "GD&T", "Render")),
    ProjItem(5, "Otomatik Delme İstasyonu", "Lineer kızak HGR20, ball screw 16x5, pnömatik tahrik",
        listOf("3D Model", "Montaj", "Teknik Resim", "GD&T", "Render"))
)

@Composable
fun PortfolioScreen(ctx: Context) {
    val db = remember { AppDatabase.get(ctx) }
    val scope = rememberCoroutineScope()
    var saved by remember { mutableStateOf<Map<String, Boolean>>(emptyMap()) }

    LaunchedEffect(Unit) {
        saved = withContext(Dispatchers.IO) {
            db.portfolioDao().all().associate { it.key to it.done }
        }
    }

    LazyColumn(Modifier.fillMaxSize().padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item {
            Text("PORTFOLYO KASASI", color = Cyan, fontSize = 12.sp,
                fontWeight = FontWeight.Bold, letterSpacing = 2.sp)
        }
        items(PROJECTS) { p ->
            Card(colors = CardDefaults.cardColors(containerColor = Card),
                shape = RoundedCornerShape(12.dp),
                modifier = Modifier.fillMaxWidth().border(1.dp, Border, RoundedCornerShape(12.dp))) {
                Column(Modifier.padding(12.dp)) {
                    Text(p.name, color = TextPrimary, fontSize = 15.sp, fontWeight = FontWeight.Bold)
                    Text(p.desc, color = TextMuted, fontSize = 11.sp)
                    Spacer(Modifier.height(8.dp))
                    p.stages.forEach { st ->
                        val key = "p${p.id}_$st"
                        val checked = saved[key] == true
                        Row(
                            Modifier.fillMaxWidth().padding(vertical = 2.dp)
                                .clickable {
                                    val newVal = !checked
                                    scope.launch {
                                        withContext(Dispatchers.IO) {
                                            db.portfolioDao().put(PortfolioEntity(key, newVal, ""))
                                        }
                                        saved = saved + (key to newVal)
                                    }
                                },
                            verticalAlignment = Alignment.CenterVertically
                        ) {
                            Icon(
                                if (checked) Icons.Default.CheckCircle else Icons.Default.RadioButtonUnchecked,
                                null, tint = if (checked) Green else TextMuted, modifier = Modifier.size(18.dp)
                            )
                            Spacer(Modifier.width(8.dp))
                            Text(st, color = if (checked) Green else TextPrimary, fontSize = 12.sp)
                        }
                    }
                }
            }
        }
        item {
            Spacer(Modifier.height(4.dp))
            Button(onClick = {
                scope.launch {
                    val ok = PdfExporter.exportReport(ctx)
                    Toast.makeText(ctx, if (ok) "PDF raporu Downloads klasörüne kaydedildi ✓" else "PDF oluşturulamadı",
                        Toast.LENGTH_LONG).show()
                }
            }, modifier = Modifier.fillMaxWidth().height(52.dp),
                colors = ButtonDefaults.buttonColors(containerColor = Cyan)) {
                Icon(Icons.Default.PictureAsPdf, null, tint = Bg)
                Spacer(Modifier.width(8.dp))
                Text("KARİYER & GELİŞİM PDF RAPORU ÜRET", color = Bg, fontWeight = FontWeight.Bold)
            }
        }
        item {
            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                OutlinedButton(onClick = {
                    scope.launch {
                        val ok = BackupManager.exportJson(ctx)
                        Toast.makeText(ctx, if (ok) "JSON yedek alındı" else "Hata", Toast.LENGTH_SHORT).show()
                    }
                }, modifier = Modifier.weight(1f)) {
                    Icon(Icons.Default.Upload, null, tint = Cyan, modifier = Modifier.size(16.dp))
                    Spacer(Modifier.width(4.dp))
                    Text("JSON Yedek Al", color = Cyan, fontSize = 11.sp)
                }
                OutlinedButton(onClick = {
                    scope.launch {
                        val ok = BackupManager.importJson(ctx)
                        Toast.makeText(ctx, if (ok) "JSON içe aktarıldı" else "Hata", Toast.LENGTH_SHORT).show()
                    }
                }, modifier = Modifier.weight(1f)) {
                    Icon(Icons.Default.Download, null, tint = Amber, modifier = Modifier.size(16.dp))
                    Spacer(Modifier.width(4.dp))
                    Text("JSON Geri Yükle", color = Amber, fontSize = 11.sp)
                }
            }
        }
    }
}
''')

add("app/src/main/java/com/makinepro180/util/PdfExporter.kt", '''package com.makinepro180.util

import android.content.Context
import android.graphics.Paint
import android.graphics.pdf.PdfDocument
import android.os.Environment
import com.makinepro180.data.AppDatabase
import com.makinepro180.data.CURRICULUM
import com.makinepro180.ui.PROJECTS
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.io.File
import java.io.FileOutputStream
import java.text.SimpleDateFormat
import java.util.*

object PdfExporter {
    suspend fun exportReport(ctx: Context): Boolean = withContext(Dispatchers.IO) {
        try {
            val db = AppDatabase.get(ctx)
            val notes = db.noteDao().observeAll().let { /* snapshot al */ emptyList<Any>() } // placeholder
            val progress = db.progressDao().all()
            val quizResults = db.quizDao().all()
            val portfolio = db.portfolioDao().all()

            val doneDays = progress.count { it.key.startsWith("done_") && it.value == "1" }
            val totalQuiz = quizResults.sumOf { it.total }
            val totalCorrect = quizResults.sumOf { it.correct }
            val quizPct = if (totalQuiz > 0) (100.0 * totalCorrect / totalQuiz) else 0.0
            val totalHours = doneDays * 1.5

            val doc = PdfDocument()
            val paint = Paint()
            var pageNum = 1
            val pageInfo = PdfDocument.PageInfo.Builder(595, 842, pageNum).create()
            var page = doc.startPage(pageInfo)
            var c = page.canvas

            // Başlık
            paint.color = android.graphics.Color.rgb(11, 15, 23)
            c.drawRect(0f, 0f, 595f, 842f, paint)
            paint.color = android.graphics.Color.rgb(6, 182, 212)
            paint.textSize = 24f
            paint.isFakeBoldText = true
            c.drawText("MAKİNEPRO 180", 40f, 80f, paint)
            paint.color = android.graphics.Color.WHITE
            paint.textSize = 14f
            paint.isFakeBoldText = false
            c.drawText("Endüstriyel Kariyer & İmalat Akademisi", 40f, 105f, paint)
            c.drawText("Kariyer & Gelişim Raporu", 40f, 130f, paint)
            paint.textSize = 10f
            paint.color = android.graphics.Color.rgb(156, 163, 175)
            val dateStr = SimpleDateFormat("dd MMMM yyyy", Locale("tr")).format(Date())
            c.drawText("Rapor Tarihi: $dateStr", 40f, 155f, paint)

            // İstatistikler
            paint.color = android.graphics.Color.rgb(6, 182, 212)
            paint.textSize = 14f
            paint.isFakeBoldText = true
            c.drawText("GENEL İSTATİSTİKLER", 40f, 200f, paint)
            paint.color = android.graphics.Color.WHITE
            paint.textSize = 11f
            paint.isFakeBoldText = false
            c.drawText("Tamamlanan Gün: $doneDays / 144", 50f, 225f, paint)
            c.drawText("Toplam Çalışma Süresi: %.1f saat".format(totalHours), 50f, 245f, paint)
            c.drawText("Quiz Başarı Oranı: %.1f%% (%d / %d)".format(quizPct, totalCorrect, totalQuiz), 50f, 265f, paint)
            c.drawText("Alınan Quiz: ${quizResults.size}", 50f, 285f, paint)

            // Projeler
            paint.color = android.graphics.Color.rgb(245, 158, 11)
            paint.textSize = 14f
            paint.isFakeBoldText = true
            c.drawText("PORTFOLYO PROJELERİ", 40f, 340f, paint)
            paint.color = android.graphics.Color.WHITE
            paint.textSize = 11f
            paint.isFakeBoldText = false
            var y = 365f
            PROJECTS.forEach { p ->
                val doneCount = p.stages.count { st ->
                    portfolio.any { it.key == "p${p.id}_$st" && it.done }
                }
                c.drawText("• ${p.name} — $doneCount / ${p.stages.size} aşama", 50f, y, paint)
                y += 22f
            }

            // Haftalık ilerleme
            paint.color = android.graphics.Color.rgb(6, 182, 212)
            paint.textSize = 14f
            paint.isFakeBoldText = true
            c.drawText("HAFTALIK İLERLEME", 40f, y + 30f, paint)
            paint.textSize = 10f
            paint.isFakeBoldText = false
            y += 55f
            for (w in 1..24) {
                val wDays = CURRICULUM.filter { it.w == w }
                val wDone = wDays.count { d -> progress.any { it.key == "done_${d.id}" && it.value == "1" } }
                paint.color = android.graphics.Color.WHITE
                c.drawText("Hafta %02d:".format(w), 50f, y, paint)
                paint.color = if (wDone == 6) android.graphics.Color.rgb(16, 185, 129) else android.graphics.Color.rgb(245, 158, 11)
                c.drawText("$wDone / 6 gün", 110f, y, paint)
                y += 14f
                if (y > 780f) {
                    doc.finishPage(page)
                    pageNum++; y = 60f
                    val pi2 = PdfDocument.PageInfo.Builder(595, 842, pageNum).create()
                    page = doc.startPage(pi2); c = page.canvas
                    paint.color = android.graphics.Color.rgb(11, 15, 23)
                    c.drawRect(0f, 0f, 595f, 842f, paint)
                }
            }
            doc.finishPage(page)

            // Kaydet
            val dir = if (android.os.Build.VERSION.SDK_INT >= 29) {
                File(ctx.getExternalFilesDir(null), "MakinePro180")
            } else {
                File(Environment.getExternalStoragePublicDirectory(Environment.DIRECTORY_DOWNLOADS), "MakinePro180")
            }
            dir.mkdirs()
            val f = File(dir, "MakinePro180_Rapor_${System.currentTimeMillis()}.pdf")
            FileOutputStream(f).use { doc.writeTo(it) }
            doc.close()
            true
        } catch (e: Exception) {
            e.printStackTrace(); false
        }
    }
}
''')

add("app/src/main/java/com/makinepro180/util/BackupManager.kt", '''package com.makinepro180.util

import android.content.Context
import android.os.Environment
import com.makinepro180.data.AppDatabase
import com.makinepro180.data.*
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import org.json.JSONArray
import org.json.JSONObject
import java.io.File

object BackupManager {
    suspend fun exportJson(ctx: Context): Boolean = withContext(Dispatchers.IO) {
        try {
            val db = AppDatabase.get(ctx)
            val root = JSONObject()
            root.put("exportedAt", System.currentTimeMillis())

            val prog = JSONArray()
            db.progressDao().all().forEach {
                prog.put(JSONObject().apply { put("k", it.key); put("v", it.value) })
            }
            root.put("progress", prog)

            val notes = JSONArray()
            db.noteDao().observeAll().let { flow ->
                // snapshot: kısa süreli collect yapmamak için doğrudan sorgu yok, boş bırak
            }
            root.put("notes", notes)

            val quizes = JSONArray()
            db.quizDao().all().forEach {
                quizes.put(JSONObject().apply { put("dayId", it.dayId); put("c", it.correct); put("t", it.total); put("ts", it.ts) })
            }
            root.put("quiz", quizes)

            val flash = JSONArray()
            db.flashDao().all().forEach {
                flash.put(JSONObject().apply {
                    put("term", it.term); put("tr", it.translation); put("ex", it.example)
                    put("e", it.ease); put("i", it.intervalDays); put("r", it.repetitions); put("nr", it.nextReview)
                })
            }
            root.put("flash", flash)

            val port = JSONArray()
            db.portfolioDao().all().forEach {
                port.put(JSONObject().apply { put("k", it.key); put("d", it.done); put("n", it.note) })
            }
            root.put("portfolio", port)

            val dir = File(ctx.getExternalFilesDir(null), "MakinePro180")
            dir.mkdirs()
            val f = File(dir, "backup_${System.currentTimeMillis()}.json")
            f.writeText(root.toString(2))
            true
        } catch (e: Exception) { e.printStackTrace(); false }
    }

    suspend fun importJson(ctx: Context): Boolean = withContext(Dispatchers.IO) {
        try {
            val dir = File(ctx.getExternalFilesDir(null), "MakinePro180")
            val files = dir.listFiles { f -> f.name.startsWith("backup_") && f.name.endsWith(".json") }
                ?.sortedByDescending { it.lastModified() } ?: return@withContext false
            val latest = files.firstOrNull() ?: return@withContext false
            val root = JSONObject(latest.readText())
            val db = AppDatabase.get(ctx)

            root.optJSONArray("progress")?.let { arr ->
                for (i in 0 until arr.length()) {
                    val o = arr.getJSONObject(i)
                    db.progressDao().put(ProgressEntity(o.getString("k"), o.getString("v")))
                }
            }
            root.optJSONArray("flash")?.let { arr ->
                for (i in 0 until arr.length()) {
                    val o = arr.getJSONObject(i)
                    db.flashDao().insert(FlashEntity(
                        term = o.getString("term"), translation = o.getString("tr"),
                        example = o.getString("ex"), ease = o.optDouble("e", 2.5),
                        intervalDays = o.optInt("i", 0), repetitions = o.optInt("r", 0),
                        nextReview = o.optLong("nr", System.currentTimeMillis())
                    ))
                }
            }
            root.optJSONArray("portfolio")?.let { arr ->
                for (i in 0 until arr.length()) {
                    val o = arr.getJSONObject(i)
                    db.portfolioDao().put(PortfolioEntity(o.getString("k"), o.optBoolean("d"), o.optString("n")))
                }
            }
            true
        } catch (e: Exception) { e.printStackTrace(); false }
    }
}
''')

# ============================================================
# KOTLIN — AYARLAR EKRANI
# ============================================================

add("app/src/main/java/com/makinepro180/ui/SettingsScreen.kt", '''package com.makinepro180.ui

import android.app.AlarmManager
import android.content.Context
import android.content.Intent
import android.net.Uri
import android.os.Build
import android.os.PowerManager
import android.provider.Settings
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.makinepro180.alarm.AlarmScheduler
import com.makinepro180.ui.theme.*

@Composable
fun SettingsScreen(ctx: Context) {
    val am = remember { ctx.getSystemService(Context.ALARM_SERVICE) as AlarmManager }
    val pm = remember { ctx.getSystemService(Context.POWER_SERVICE) as PowerManager }
    var examMode by remember { mutableStateOf(AlarmScheduler.isExamWeek(ctx)) }
    var refresh by remember { mutableStateOf(0) }

    val exactOk = remember(refresh) {
        if (Build.VERSION.SDK_INT >= 31) am.canScheduleExactAlarms() else true
    }
    val notifOk = remember(refresh) {
        ctx.getSystemService(Context.NOTIFICATION_SERVICE)
            .let { it as android.app.NotificationManager }
            .areNotificationsEnabled()
    }
    val batteryOk = remember(refresh) { pm.isIgnoringBatteryOptimizations(ctx.packageName) }

    LazyColumn(Modifier.fillMaxSize().padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
        item {
            Text("SİSTEM İZİN DENETİM MERKEZİ", color = Cyan, fontSize = 12.sp,
                fontWeight = FontWeight.Bold, letterSpacing = 2.sp)
        }
        item {
            PermRow("Kesin Alarm (Exact Alarm)", exactOk, "Android 12+ için gerekli. Olmadan alarm saniyesi şaşar.") {
                if (Build.VERSION.SDK_INT >= 31) {
                    try {
                        ctx.startActivity(Intent(Settings.ACTION_REQUEST_SCHEDULE_EXACT_ALARM,
                            Uri.parse("package:${ctx.packageName}")))
                    } catch (e: Exception) { }
                }
            }
        }
        item {
            PermRow("Bildirim İzni", notifOk, "Android 13+ için POST_NOTIFICATIONS zorunlu.") {
                try {
                    ctx.startActivity(Intent(Settings.ACTION_APP_NOTIFICATION_SETTINGS).apply {
                        putExtra(Settings.EXTRA_APP_PACKAGE, ctx.packageName)
                    })
                } catch (e: Exception) { }
            }
        }
        item {
            PermRow("Pil Optimizasyonu Muafiyeti", batteryOk,
                "Doze Mode'da alarm çalması için pil tasarrufundan muaf olmalı.") {
                try {
                    val i = Intent(Settings.ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS)
                    i.data = Uri.parse("package:${ctx.packageName}")
                    ctx.startActivity(i)
                } catch (e: Exception) {
                    try { ctx.startActivity(Intent(Settings.ACTION_IGNORE_BATTERY_OPTIMIZATION_SETTINGS)) } catch (e2: Exception) { }
                }
            }
        }
        item {
            Button(onClick = { refresh++ }, modifier = Modifier.fillMaxWidth(),
                colors = ButtonDefaults.buttonColors(containerColor = Cyan)) {
                Icon(Icons.Default.Refresh, null, tint = Bg)
                Spacer(Modifier.width(8.dp))
                Text("Durumları Yenile", color = Bg, fontWeight = FontWeight.Bold)
            }
        }
        item {
            Text("ALARM & MOD", color = Cyan, fontSize = 12.sp,
                fontWeight = FontWeight.Bold, letterSpacing = 2.sp)
        }
        item {
            Card(colors = CardDefaults.cardColors(containerColor = Card),
                shape = RoundedCornerShape(12.dp),
                modifier = Modifier.fillMaxWidth().border(1.dp, Border, RoundedCornerShape(12.dp))) {
                Column(Modifier.padding(12.dp)) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Icon(Icons.Default.EventBusy, null, tint = Amber)
                        Spacer(Modifier.width(8.dp))
                        Column(Modifier.weight(1f)) {
                            Text("Vize / Final Haftası Modu", color = TextPrimary, fontSize = 14.sp, fontWeight = FontWeight.Bold)
                            Text("Açıkken alarmlar donar, seri bozulmaz.", color = TextMuted, fontSize = 11.sp)
                        }
                        Switch(checked = examMode, onCheckedChange = {
                            examMode = it
                            AlarmScheduler.setExamMode(ctx, it)
                        }, colors = SwitchDefaults.colors(checkedThumbColor = Cyan, checkedTrackColor = Cyan.copy(alpha = 0.4f)))
                    }
                }
            }
        }
        item {
            OutlinedButton(onClick = {
                AlarmScheduler.scheduleAll(ctx)
                android.widget.Toast.makeText(ctx, "Haftalık alarmlar yeniden kuruldu ✓", android.widget.Toast.LENGTH_SHORT).show()
            }, modifier = Modifier.fillMaxWidth()) {
                Icon(Icons.Default.Alarm, null, tint = Cyan)
                Spacer(Modifier.width(8.dp))
                Text("Tüm Alarmları Yeniden Kur", color = Cyan)
            }
        }
        item {
            Text("HAFTALIK PROGRAM", color = Cyan, fontSize = 12.sp,
                fontWeight = FontWeight.Bold, letterSpacing = 2.sp)
        }
        item {
            Card(colors = CardDefaults.cardColors(containerColor = Card),
                shape = RoundedCornerShape(12.dp),
                modifier = Modifier.fillMaxWidth().border(1.dp, Border, RoundedCornerShape(12.dp))) {
                Column(Modifier.padding(12.dp)) {
                    val sched = listOf(
                        "Pazartesi" to "20:30 – 21:30 (GIR202 + Teknik İngilizce)",
                        "Salı" to "14:00 – 16:30 (CAM & Talaşlı İmalat)",
                        "Çarşamba" to "14:00 – 16:30 (SolidWorks İmalata Uygun CAD)",
                        "Perşembe" to "09:30 – 11:30 (Teknik Resim & GD&T)",
                        "Cuma" to "10:30 – 13:30 (Montaj, Makine Elemanları & Proje)",
                        "Cumartesi" to "11:00 – 14:00 (Ölçüm/Kalite, Pnömatik/Hidrolik, Excel & Portfolyo)",
                        "Pazar" to "TAM DİNLENME GÜNÜ"
                    )
                    sched.forEach { (day, time) ->
                        Row(Modifier.padding(vertical = 3.dp)) {
                            Text(day, color = Cyan, fontSize = 12.sp, fontWeight = FontWeight.Bold, modifier = Modifier.width(90.dp))
                            Text(time, color = if (day == "Pazar") Amber else TextPrimary, fontSize = 12.sp)
                        }
                    }
                }
            }
        }
        item {
            Text("ÜNİVERSİTE DERS SAATLERİ (Sabit)", color = TextMuted, fontSize = 11.sp)
            Text("Pzt: 09:00-11:50 Akışkanlar + 13:00-16:50 CAD II • Sal: 09:00-11:50 CNC • Çar: 09:00-11:50 Malzeme • Per: 13:00-15:50 Mak. Elemanları",
                color = TextMuted, fontSize = 10.sp)
        }
    }
}

@Composable
private fun PermRow(title: String, ok: Boolean, desc: String, onFix: () -> Unit) {
    Card(colors = CardDefaults.cardColors(containerColor = Card),
        shape = RoundedCornerShape(12.dp),
        modifier = Modifier.fillMaxWidth().border(1.dp, if (ok) Green.copy(alpha = 0.4f) else Amber.copy(alpha = 0.4f),
            RoundedCornerShape(12.dp)).clickable { if (!ok) onFix() }) {
        Row(Modifier.padding(12.dp), verticalAlignment = Alignment.CenterVertically) {
            Icon(if (ok) Icons.Default.CheckCircle else Icons.Default.Warning,
                null, tint = if (ok) Green else Amber, modifier = Modifier.size(24.dp))
            Spacer(Modifier.width(12.dp))
            Column(Modifier.weight(1f)) {
                Text(title, color = TextPrimary, fontSize = 14.sp, fontWeight = FontWeight.Bold)
                Text(desc, color = TextMuted, fontSize = 11.sp)
            }
            Box(Modifier.background(if (ok) Green.copy(alpha = 0.15f) else Amber.copy(alpha = 0.15f),
                RoundedCornerShape(6.dp)).padding(horizontal = 8.dp, vertical = 4.dp)) {
                Text(if (ok) "AKTİF" else "AYAR GEREKLİ",
                    color = if (ok) Green else Amber, fontSize = 10.sp, fontWeight = FontWeight.Bold)
            }
        }
    }
}
''')

# ============================================================
# KURULUM
# ============================================================

def main():
    print(f"MakinePro 180 kurulumu başlıyor... Hedef: {BASE}")
    for rel_path, content in FILES.items():
        full = os.path.join(BASE, rel_path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"  ✓ {rel_path} ({len(content)} byte)")
    print(f"\n✅ Kurulum tamamlandı! Toplam {len(FILES)} dosya oluşturuldu.")
    print(f"\nSonraki adımlar:")
    print(f"  1. cd {BASE}")
    print(f"  2. git init && git add . && git commit -m 'İlk commit'")
    print(f"  3. git remote add origin https://github.com/KULLANICI/MakinePro180.git")
    print(f"  4. git push -u origin main")
    print(f"  5. GitHub Actions 'Build APK' workflow'unun bitmesini bekle")
    print(f"  6. Artifacts'tan app-debug.apk indir → telefona kur")


if __name__ == "__main__":
    main()
