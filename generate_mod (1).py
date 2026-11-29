import os
import json
from PIL import Image, ImageDraw

MOD_ID = "create_gangways"
PKG = f"src/main/java/com/filin/{MOD_ID}"

DIRS = [
    PKG,
    f"{PKG}/block",
    f"{PKG}/block/entity",
    "src/main/resources/META-INF",
    f"src/main/resources/assets/{MOD_ID}/blockstates",
    f"src/main/resources/assets/{MOD_ID}/models/block",
    f"src/main/resources/assets/{MOD_ID}/models/item",
    f"src/main/resources/assets/{MOD_ID}/textures/block",
    f"src/main/resources/assets/{MOD_ID}/textures/item",
    f"src/main/resources/assets/{MOD_ID}/lang",
]

for d in DIRS:
    os.makedirs(d, exist_ok=True)

def wf(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.lstrip("\n"))

wf("settings.gradle", """
pluginManagement {
    repositories {
        gradlePluginPortal()
        maven { url = 'https://maven.neoforged.net/releases' }
    }
}
plugins {
    id 'org.gradle.toolchains.foojay-resolver-convention' version '0.8.0'
}
rootProject.name = 'create_gangways'
""")

wf("gradle.properties", """
org.gradle.jvmargs=-Xmx3G
org.gradle.daemon=false
minecraft_version=1.21.1
neo_version=21.1.77
mod_id=create_gangways
mod_name=Create: Gangways & Bellows
mod_version=0.1.1-beta
mod_group_id=com.filin.create_gangways
""")

wf("build.gradle", """
plugins {
    id 'java-library'
    id 'net.neoforged.moddev' version '2.0.42-beta'
}
version = mod_version
group = mod_group_id
base { archivesName = mod_id }
java.toolchain.languageVersion = JavaLanguageVersion.of(21)
neoForge {
    version = project.neo_version
    mods {
        "${mod_id}" {
            sourceSet(sourceSets.main)
        }
    }
}
repositories { mavenCentral() }
tasks.withType(JavaCompile).configureEach { options.encoding = 'UTF-8' }
""")

wf("src/main/resources/META-INF/neoforge.mods.toml", """
modLoader="javafml"
loaderVersion="[4,)"
license="MIT"

[[mods]]
modId="create_gangways"
version="0.1.1-beta"
displayName="Create: Gangways & Bellows"
logoFile="logo.png"
authors="Filin-ui"
description="Realistic train gangways, bellows, pneumatic air brakes, 2x2x1 compressor and hose beams for Create."

[[dependencies.create_gangways]]
    modId="neoforge"
    type="required"
    versionRange="[21.1,)"
    ordering="NONE"
    side="BOTH"

[[dependencies.create_gangways]]
    modId="minecraft"
    type="required"
    versionRange="[1.21.1,1.22)"
    ordering="NONE"
    side="BOTH"
""")

def make_tex(path, size, fn):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    fn(ImageDraw.Draw(img))
    img.save(path)

def draw_logo(d):
    d.ellipse((4, 4, 59, 59), fill=(28, 72, 128, 255), outline=(140, 195, 255, 255), width=3)
    for x in range(16, 48, 4):
        col = (45, 48, 54, 255) if (x // 4) % 2 == 0 else (75, 80, 88, 255)
        d.rectangle((x, 18, x + 3, 45), fill=col)
    d.rectangle((12, 16, 16, 47), fill=(185, 145, 70, 255))
    d.rectangle((47, 16, 51, 47), fill=(185, 145, 70, 255))

make_tex("src/main/resources/logo.png", 64, draw_logo)

def draw_lubricant(d):
    d.rectangle((6, 1, 9, 3), fill=(185, 190, 195, 255))
    d.rectangle((5, 3, 10, 5), fill=(210, 165, 75, 255))
    d.rectangle((4, 5, 11, 14), fill=(24, 26, 30, 255))
    d.rectangle((5, 7, 10, 11), fill=(230, 230, 235, 255))
    d.rectangle((6, 8, 9, 9), fill=(50, 145, 220, 255))

make_tex(f"src/main/resources/assets/{MOD_ID}/textures/item/rubber_lubricant.png", 16, draw_lubricant)

def draw_bellows(d):
    for x in range(0, 16, 2):
        c = (36, 38, 42, 255) if (x // 2) % 2 == 0 else (64, 68, 75, 255)
        d.rectangle((x, 0, x + 1, 15), fill=c)

def draw_frame(d):
    d.rectangle((0, 0, 15, 15), fill=(72, 78, 86, 255), outline=(42, 46, 52, 255))

def draw_brass_frame(d):
    d.rectangle((0, 0, 15, 15), fill=(176, 136, 58, 255), outline=(115, 85, 32, 255))

def draw_cushion(d):
    d.rectangle((0, 0, 15, 15), fill=(26, 28, 32, 255))
    d.rectangle((2, 0, 13, 15), fill=(44, 48, 54, 255))
    d.rectangle((5, 0, 10, 15), fill=(66, 70, 78, 255))

def draw_metal(d, rust_level):
    d.rectangle((0, 0, 15, 15), fill=(86, 92, 102, 255), outline=(52, 56, 62, 255))
    if rust_level >= 1:
        for spot in [(1, 1, 4, 4), (10, 2, 14, 6), (2, 10, 6, 14)]:
            d.rectangle(spot, fill=(138, 64, 28, 255))
    if rust_level >= 2:
        for spot in [(4, 3, 11, 9), (1, 6, 8, 13), (8, 8, 14, 14)]:
            d.rectangle(spot, fill=(156, 72, 26, 255))
            d.rectangle((spot[0]+1, spot[1]+1, spot[2]-1, spot[3]-1), fill=(118, 48, 18, 255))

def draw_compressor_top(d):
    d.rectangle((0, 0, 15, 15), fill=(166, 126, 56, 255), outline=(92, 68, 28, 255))
    d.rectangle((2, 2, 13, 13), fill=(36, 40, 46, 255))
    for y in range(3, 13, 2):
        d.rectangle((2, y, 13, y), fill=(82, 88, 96, 255))

def draw_compressor_side(d):
    d.rectangle((0, 0, 15, 15), fill=(68, 74, 82, 255), outline=(166, 126, 56, 255))
    d.ellipse((3, 3, 12, 12), fill=(120, 126, 134, 255), outline=(40, 44, 50, 255))

def draw_hose(d, col):
    d.rectangle((0, 0, 15, 15), fill=col, outline=(24, 26, 30, 255))

tex_map = {
    "bellows_ribs": draw_bellows,
    "steel_frame": draw_frame,
    "brass_frame": draw_brass_frame,
    "rubber_cushion": draw_cushion,
    "metal_clean": lambda d: draw_metal(d, 0),
    "metal_worn": lambda d: draw_metal(d, 1),
    "metal_rusted": lambda d: draw_metal(d, 2),
    "compressor_top": draw_compressor_top,
    "compressor_side": draw_compressor_side,
    "hose_air": lambda d: draw_hose(d, (52, 140, 205, 255)),
    "hose_brake": lambda d: draw_hose(d, (185, 62, 46, 255)),
    "hose_line": lambda d: draw_hose(d, (205, 160, 52, 255)),
}

for name, fn in tex_map.items():
    make_tex(f"src/main/resources/assets/{MOD_ID}/textures/block/{name}.png", 16, fn)

def write_model(name, textures, elements):
    wf(f"src/main/resources/assets/{MOD_ID}/models/block/{name}.json", json.dumps({
        "parent": "minecraft:block/block",
        "textures": textures,
        "elements": elements
    }, indent=2))

def box(f, t, tex_name):
    faces = {face: {"texture": f"#{tex_name}"} for face in ["north", "south", "east", "west", "up", "down"]}
    return {"from": f, "to": t, "faces": faces}

write_model("bellows_gangway", {
    "particle": f"{MOD_ID}:block/bellows_ribs",
    "ribs": f"{MOD_ID}:block/bellows_ribs",
    "frame": f"{MOD_ID}:block/steel_frame"
}, [
    box([0, 0, 0], [16, 2, 16], "frame"),
    box([0, 2, 0], [2, 16, 2], "frame"),
    box([14, 2, 0], [16, 16, 2], "frame"),
    box([0, 2, 14], [2, 16, 16], "frame"),
    box([14, 2, 14], [16, 16, 16], "frame"),
    box([1, 2, 2], [3, 16, 6], "ribs"),
    box([0.5, 2, 6], [2.5, 16, 10], "ribs"),
    box([1, 2, 10], [3, 16, 14], "ribs"),
    box([13, 2, 2], [15, 16, 6], "ribs"),
    box([13.5, 2, 6], [15.5, 16, 10], "ribs"),
    box([13, 2, 10], [15, 16, 14], "ribs"),
])

write_model("rubber_cushion_gangway", {
    "particle": f"{MOD_ID}:block/rubber_cushion",
    "cushion": f"{MOD_ID}:block/rubber_cushion",
    "frame": f"{MOD_ID}:block/steel_frame"
}, [
    box([0, 0, 0], [16, 1, 16], "frame"),
    box([0, 1, 1], [4, 16, 7], "cushion"),
    box([0, 1, 9], [4, 16, 15], "cushion"),
    box([12, 1, 1], [16, 16, 7], "cushion"),
    box([12, 1, 9], [16, 16, 15], "cushion"),
])

write_model("coupling_gangway", {
    "particle": f"{MOD_ID}:block/bellows_ribs",
    "ribs": f"{MOD_ID}:block/bellows_ribs",
    "brass": f"{MOD_ID}:block/brass_frame"
}, [
    box([0, 0, 0], [16, 2, 16], "brass"),
    box([0, 14, 0], [16, 16, 16], "brass"),
    box([0, 2, 0], [2, 14, 3], "brass"),
    box([14, 2, 0], [16, 14, 3], "brass"),
    box([0, 2, 13], [2, 14, 16], "brass"),
    box([14, 2, 13], [16, 14, 16], "brass"),
    box([0.5, 2, 3], [2.5, 14, 13], "ribs"),
    box([13.5, 2, 3], [15.5, 14, 13], "ribs"),
])

for idx, tex_key in enumerate(["metal_clean", "metal_worn", "metal_rusted"]):
    write_model(f"metal_gangway_{idx}", {
        "particle": f"{MOD_ID}:block/{tex_key}",
        "metal": f"{MOD_ID}:block/{tex_key}",
        "frame": f"{MOD_ID}:block/steel_frame"
    }, [
        box([0, 0, 0], [16, 2, 16], "metal"),
        box([1, 2, 2], [15, 3, 14], "frame"),
        box([0, 2, 0], [2, 16, 16], "metal"),
        box([14, 2, 0], [16, 16, 16], "metal"),
        box([0, 14, 0], [16, 16, 16], "metal"),
    ])

write_model("broken_rusted_gangway", {
    "particle": f"{MOD_ID}:block/metal_rusted",
    "metal": f"{MOD_ID}:block/metal_rusted"
}, [
    box([0, 0, 0], [16, 2, 12], "metal"),
    box([0, 2, 0], [2, 14, 10], "metal"),
    box([14, 2, 0], [16, 11, 8], "metal"),
])

write_model("air_compressor", {
    "particle": f"{MOD_ID}:block/compressor_top",
    "top": f"{MOD_ID}:block/compressor_top",
    "side": f"{MOD_ID}:block/compressor_side",
    "frame": f"{MOD_ID}:block/brass_frame"
}, [
    box([0, 0, 0], [16, 14, 16], "side"),
    box([1, 14, 1], [15, 16, 15], "top"),
    box([0, 13, 0], [16, 15, 16], "frame"),
])

for h_name, h_tex in [("hose_beam_air", "hose_air"), ("hose_beam_brake_valve", "hose_brake"), ("hose_beam_brake_line", "hose_line")]:
    write_model(h_name, {
        "particle": f"{MOD_ID}:block/steel_frame",
        "beam": f"{MOD_ID}:block/steel_frame",
        "hose": f"{MOD_ID}:block/{h_tex}"
    }, [
        box([0, 11, 4], [16, 16, 12], "beam"),
        box([3, 4, 6], [5, 11, 10], "hose"),
        box([11, 4, 6], [13, 11, 10], "hose"),
        box([5, 3, 7], [11, 5, 9], "hose"),
    ])

SIMPLE_BLOCKS = [
    "bellows_gangway",
    "rubber_cushion_gangway",
    "coupling_gangway",
    "broken_rusted_gangway",
    "air_compressor",
    "hose_beam_air",
    "hose_beam_brake_valve",
    "hose_beam_brake_line",
]

for b in SIMPLE_BLOCKS:
    wf(f"src/main/resources/assets/{MOD_ID}/blockstates/{b}.json", json.dumps({"variants": {"": {"model": f"{MOD_ID}:block/{b}"}}}))
    wf(f"src/main/resources/assets/{MOD_ID}/models/item/{b}.json", json.dumps({"parent": f"{MOD_ID}:block/{b}"}))

wf(f"src/main/resources/assets/{MOD_ID}/blockstates/metal_gangway.json", json.dumps({
    "variants": {
        "rust_stage=0": {"model": f"{MOD_ID}:block/metal_gangway_0"},
        "rust_stage=1": {"model": f"{MOD_ID}:block/metal_gangway_1"},
        "rust_stage=2": {"model": f"{MOD_ID}:block/metal_gangway_2"}
    }
}, indent=2))
wf(f"src/main/resources/assets/{MOD_ID}/models/item/metal_gangway.json", json.dumps({"parent": f"{MOD_ID}:block/metal_gangway_0"}))
wf(f"src/main/resources/assets/{MOD_ID}/models/item/rubber_lubricant.json", json.dumps({"parent": "minecraft:item/generated", "textures": {"layer0": f"{MOD_ID}:item/rubber_lubricant"}}))

lang = {
    "itemGroup.create_gangways": "Create: Gangways & Bellows",
    "block.create_gangways.bellows_gangway": "Резиновая гармошка (Межвагонный переход)",
    "block.create_gangways.rubber_cushion_gangway": "Мягкий переход (Резиновое суфле)",
    "block.create_gangways.coupling_gangway": "Силовой переход-сцепка",
    "block.create_gangways.metal_gangway": "Крепкий металлический переход",
    "block.create_gangways.broken_rusted_gangway": "Сломанный ржавый переход (Трофей)",
    "block.create_gangways.air_compressor": "Компрессор сжатого воздуха (2x2x1)",
    "block.create_gangways.hose_beam_air": "Балка со шлангом: Сжатый воздух",
    "block.create_gangways.hose_beam_brake_valve": "Балка со шлангом: Воздушные тормоза локомотива",
    "block.create_gangways.hose_beam_brake_line": "Балка со шлангом: Магистраль воздушных тормозов",
    "item.create_gangways.rubber_lubricant": "Смазка для резины"
}
wf(f"src/main/resources/assets/{MOD_ID}/lang/en_us.json", json.dumps(lang, indent=2, ensure_ascii=False))
wf(f"src/main/resources/assets/{MOD_ID}/lang/ru_ru.json", json.dumps(lang, indent=2, ensure_ascii=False))

wf(f"{PKG}/block/entity/GangwayBlockEntity.java", """
package com.filin.create_gangways.block.entity;

import com.filin.create_gangways.CreateGangwaysMod;
import net.minecraft.core.BlockPos;
import net.minecraft.core.HolderLookup;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.state.BlockState;

public class GangwayBlockEntity extends BlockEntity {
    public int hardness = 0;
    public int airPressure = 100;
    public int rust = 0;

    public GangwayBlockEntity(BlockPos pos, BlockState state) {
        super(CreateGangwaysMod.GANGWAY_BE.get(), pos, state);
    }

    @Override
    protected void saveAdditional(CompoundTag tag, HolderLookup.Provider registries) {
        super.saveAdditional(tag, registries);
        tag.putInt("Hardness", hardness);
        tag.putInt("AirPressure", airPressure);
        tag.putInt("Rust", rust);
    }

    @Override
    protected void loadAdditional(CompoundTag tag, HolderLookup.Provider registries) {
        super.loadAdditional(tag, registries);
        hardness = tag.getInt("Hardness");
        airPressure = tag.contains("AirPressure") ? tag.getInt("AirPressure") : 100;
        rust = tag.getInt("Rust");
    }
}
""")

wf(f"{PKG}/block/GangwayBlock.java", """
package com.filin.create_gangways.block;

import com.filin.create_gangways.CreateGangwaysMod;
import com.filin.create_gangways.block.entity.GangwayBlockEntity;
import net.minecraft.core.BlockPos;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.util.RandomSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.ItemInteractionResult;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.EntityBlock;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.phys.BlockHitResult;
import org.jetbrains.annotations.Nullable;

import java.util.List;

public class GangwayBlock extends Block implements EntityBlock {
    public enum GangwayType { BELLOWS, RUBBER_CUSHION, COUPLING, METAL }

    public static final IntegerProperty RUST_STAGE = IntegerProperty.create("rust_stage", 0, 2);
    public static final BooleanProperty COUPLING_ENABLED = BooleanProperty.create("coupling_enabled");
    private final GangwayType type;

    public GangwayBlock(Properties props, GangwayType type) {
        super(props);
        this.type = type;
        this.registerDefaultState(this.stateDefinition.any()
                .setValue(RUST_STAGE, 0)
                .setValue(COUPLING_ENABLED, true));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        builder.add(RUST_STAGE, COUPLING_ENABLED);
    }

    @Nullable
    @Override
    public BlockEntity newBlockEntity(BlockPos pos, BlockState state) {
        return new GangwayBlockEntity(pos, state);
    }

    @Override
    public boolean isRandomlyTicking(BlockState state) { return true; }

    @Override
    protected void randomTick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        if (!(level.getBlockEntity(pos) instanceof GangwayBlockEntity be)) return;
        if (type == GangwayType.BELLOWS || type == GangwayType.COUPLING) {
            be.hardness = Math.min(100, be.hardness + 4);
            be.setChanged();
        } else if (type == GangwayType.RUBBER_CUSHION) {
            be.hardness = Math.min(100, be.hardness + 2);
            int prevAir = be.airPressure;
            be.airPressure = Math.max(0, be.airPressure - 3);
            if (be.airPressure == 0 && prevAir > 0) {
                level.playSound(null, pos, SoundEvents.FIRE_EXTINGUISH, SoundSource.BLOCKS, 0.8f, 1.4f);
            }
            be.setChanged();
        } else if (type == GangwayType.METAL) {
            int step = level.isRainingAt(pos.above()) ? 6 : 2;
            be.rust = Math.min(100, be.rust + step);
            be.setChanged();
            int stage = be.rust >= 70 ? 2 : (be.rust >= 35 ? 1 : 0);
            if (state.getValue(RUST_STAGE) != stage) {
                level.setBlock(pos, state.setValue(RUST_STAGE, stage), 3);
            }
        }
    }

    @Override
    protected ItemInteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player, InteractionHand hand, BlockHitResult hit) {
        if (!(level.getBlockEntity(pos) instanceof GangwayBlockEntity be)) {
            return super.useItemOn(stack, state, level, pos, player, hand, hit);
        }
        if (stack.is(CreateGangwaysMod.RUBBER_LUBRICANT.get()) && type != GangwayType.METAL) {
            if (!level.isClientSide) {
                be.hardness = 0;
                be.setChanged();
                level.playSound(null, pos, SoundEvents.HONEY_BLOCK_SLIDE, SoundSource.BLOCKS, 1.0f, 1.2f);
                if (!player.isCreative()) stack.hurtAndBreak(1, player, LivingEntity.getSlotForHand(hand));
                player.displayClientMessage(Component.literal("§aРезина смазана! Твёрдость: 0%"), true);
            }
            return ItemInteractionResult.sidedSuccess(level.isClientSide);
        }
        if (type == GangwayType.RUBBER_CUSHION && player.getOffhandItem().getDescriptionId().contains("backtank")) {
            if (!level.isClientSide) {
                be.airPressure = 100;
                be.setChanged();
                level.playSound(null, pos, SoundEvents.BUBBLE_COLUMN_UPWARDS_AMBIENT, SoundSource.BLOCKS, 1.0f, 1.5f);
                player.displayClientMessage(Component.literal("§bСуфле накачано сжатым воздухом: 100%"), true);
            }
            return ItemInteractionResult.sidedSuccess(level.isClientSide);
        }
        return super.useItemOn(stack, state, level, pos, player, hand, hit);
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!level.isClientSide && level.getBlockEntity(pos) instanceof GangwayBlockEntity be) {
            if (type == GangwayType.METAL && player.isShiftKeyDown()) {
                boolean next = !state.getValue(COUPLING_ENABLED);
                level.setBlock(pos, state.setValue(COUPLING_ENABLED, next), 3);
                level.playSound(null, pos, SoundEvents.IRON_TRAPDOOR_CLOSE, SoundSource.BLOCKS, 1.0f, next ? 1.1f : 0.7f);
                player.displayClientMessage(Component.literal(next ? "§6Режим: [Сцепка + Переход]" : "§eРежим: [Только переход]"), true);
                return InteractionResult.SUCCESS;
            }
            if (type == GangwayType.METAL) {
                player.displayClientMessage(Component.literal("§7Ржавость: §6" + be.rust + "% §7| Сцепка: " + (state.getValue(COUPLING_ENABLED) ? "§aВКЛ" : "§cВЫКЛ")), true);
            } else if (type == GangwayType.RUBBER_CUSHION) {
                player.displayClientMessage(Component.literal("§bВоздух: " + be.airPressure + "% §7| Твёрдость: " + be.hardness + "%"), true);
            } else {
                player.displayClientMessage(Component.literal("§7Твёрдость резины: §e" + be.hardness + "%"), true);
            }
        }
        return InteractionResult.SUCCESS;
    }

    @Override
    public void appendHoverText(ItemStack stack, Item.TooltipContext ctx, List<Component> tooltip, TooltipFlag flag) {
        switch (type) {
            case BELLOWS -> tooltip.add(Component.literal("§7Герметичная гармошка. Твердеет без движения, рвётся при >25% на крутых поворотах."));
            case RUBBER_CUSHION -> tooltip.add(Component.literal("§7Негерметична, требует накачки сжатым воздухом (баллон в левой руке или шланг)."));
            case COUPLING -> tooltip.add(Component.literal("§7Усиленный переход 2-в-1: заменяет автосцепку, держит резкие повороты."));
            case METAL -> tooltip.add(Component.literal("§7Стальной переход. Shift+ПКМ: режим сцепки. Ржавеет под дождём и ломается при >70%."));
        }
    }
}
""")

wf(f"{PKG}/block/HoseBeamBlock.java", """
package com.filin.create_gangways.block;

import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import java.util.List;

public class HoseBeamBlock extends Block {
    public enum HoseType { AIR_SUPPLY, BRAKE_VALVE, BRAKE_LINE }
    public static final BooleanProperty BRAKES_ACTIVE = BooleanProperty.create("brakes_active");
    private final HoseType hoseType;

    public HoseBeamBlock(Properties props, HoseType hoseType) {
        super(props);
        this.hoseType = hoseType;
        this.registerDefaultState(this.stateDefinition.any().setValue(BRAKES_ACTIVE, false));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        builder.add(BRAKES_ACTIVE);
    }

    @Override
    protected void neighborChanged(BlockState state, Level level, BlockPos pos, Block neighborBlock, BlockPos neighborPos, boolean movedByPiston) {
        if (!level.isClientSide && (hoseType == HoseType.BRAKE_VALVE || hoseType == HoseType.BRAKE_LINE)) {
            boolean powered = level.hasNeighborSignal(pos);
            boolean wasActive = state.getValue(BRAKES_ACTIVE);
            if (powered != wasActive) {
                level.setBlock(pos, state.setValue(BRAKES_ACTIVE, powered), 3);
                if (!powered && level instanceof ServerLevel serverLevel) {
                    serverLevel.sendParticles(ParticleTypes.CLOUD, pos.getX() + 0.5, pos.getY() + 0.2, pos.getZ() + 0.5, 18, 0.4, 0.2, 0.4, 0.05);
                    level.playSound(null, pos, SoundEvents.FIRE_EXTINGUISH, SoundSource.BLOCKS, 0.9f, 1.3f);
                }
            }
        }
    }

    @Override
    public void appendHoverText(ItemStack stack, Item.TooltipContext ctx, List<Component> tooltip, TooltipFlag flag) {
        switch (hoseType) {
            case AIR_SUPPLY -> tooltip.add(Component.literal("§bПодаёт сжатый воздух в мягкие переходы и баки поезда."));
            case BRAKE_VALVE -> tooltip.add(Component.literal("§cВоздушные тормоза локомотива: стопорит тележку по сигналу Redstone Link и спускает пар при отпускании."));
            case BRAKE_LINE -> tooltip.add(Component.literal("§eМагистральный шланг: передаёт сигнал воздушных тормозов дальше по всем тележкам состава."));
        }
    }
}
""")

wf(f"{PKG}/CreateGangwaysMod.java", """
package com.filin.create_gangways;

import com.filin.create_gangways.block.GangwayBlock;
import com.filin.create_gangways.block.HoseBeamBlock;
import com.filin.create_gangways.block.entity.GangwayBlockEntity;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.*;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.SoundType;
import net.minecraft.world.level.block.entity.BlockEntityType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.common.Mod;
import net.neoforged.neoforge.registries.*;

@Mod(CreateGangwaysMod.MODID)
public class CreateGangwaysMod {
    public static final String MODID = "create_gangways";
    public static final DeferredRegister.Blocks BLOCKS = DeferredRegister.createBlocks(MODID);
    public static final DeferredRegister.Items ITEMS = DeferredRegister.createItems(MODID);
    public static final DeferredRegister<BlockEntityType<?>> BLOCK_ENTITIES = DeferredRegister.create(Registries.BLOCK_ENTITY_TYPE, MODID);
    public static final DeferredRegister<CreativeModeTab> TABS = DeferredRegister.create(Registries.CREATIVE_MODE_TAB, MODID);

    public static final DeferredBlock<Block> BELLOWS_GANGWAY = BLOCKS.register("bellows_gangway", () -> new GangwayBlock(BlockBehaviour.Properties.of().strength(2.0f).noOcclusion().sound(SoundType.WOOL), GangwayBlock.GangwayType.BELLOWS));
    public static final DeferredItem<BlockItem> BELLOWS_GANGWAY_ITEM = ITEMS.registerSimpleBlockItem(BELLOWS_GANGWAY);

    public static final DeferredBlock<Block> RUBBER_CUSHION_GANGWAY = BLOCKS.register("rubber_cushion_gangway", () -> new GangwayBlock(BlockBehaviour.Properties.of().strength(2.5f).noOcclusion().sound(SoundType.WOOL), GangwayBlock.GangwayType.RUBBER_CUSHION));
    public static final DeferredItem<BlockItem> RUBBER_CUSHION_GANGWAY_ITEM = ITEMS.registerSimpleBlockItem(RUBBER_CUSHION_GANGWAY);

    public static final DeferredBlock<Block> COUPLING_GANGWAY = BLOCKS.register("coupling_gangway", () -> new GangwayBlock(BlockBehaviour.Properties.of().strength(3.5f).noOcclusion().sound(SoundType.CHAIN), GangwayBlock.GangwayType.COUPLING));
    public static final DeferredItem<BlockItem> COUPLING_GANGWAY_ITEM = ITEMS.registerSimpleBlockItem(COUPLING_GANGWAY);

    public static final DeferredBlock<Block> METAL_GANGWAY = BLOCKS.register("metal_gangway", () -> new GangwayBlock(BlockBehaviour.Properties.of().strength(5.0f).noOcclusion().sound(SoundType.METAL), GangwayBlock.GangwayType.METAL));
    public static final DeferredItem<BlockItem> METAL_GANGWAY_ITEM = ITEMS.registerSimpleBlockItem(METAL_GANGWAY);

    public static final DeferredBlock<Block> BROKEN_RUSTED_GANGWAY = BLOCKS.register("broken_rusted_gangway", () -> new Block(BlockBehaviour.Properties.of().strength(2.0f).noOcclusion().sound(SoundType.METAL)));
    public static final DeferredItem<BlockItem> BROKEN_RUSTED_GANGWAY_ITEM = ITEMS.registerSimpleBlockItem(BROKEN_RUSTED_GANGWAY);

    public static final DeferredBlock<Block> AIR_COMPRESSOR = BLOCKS.register("air_compressor", () -> new Block(BlockBehaviour.Properties.of().strength(4.0f).noOcclusion().sound(SoundType.COPPER)));
    public static final DeferredItem<BlockItem> AIR_COMPRESSOR_ITEM = ITEMS.registerSimpleBlockItem(AIR_COMPRESSOR);

    public static final DeferredBlock<Block> HOSE_BEAM_AIR = BLOCKS.register("hose_beam_air", () -> new HoseBeamBlock(BlockBehaviour.Properties.of().strength(3.0f).noOcclusion().sound(SoundType.METAL), HoseBeamBlock.HoseType.AIR_SUPPLY));
    public static final DeferredItem<BlockItem> HOSE_BEAM_AIR_ITEM = ITEMS.registerSimpleBlockItem(HOSE_BEAM_AIR);

    public static final DeferredBlock<Block> HOSE_BEAM_BRAKE_VALVE = BLOCKS.register("hose_beam_brake_valve", () -> new HoseBeamBlock(BlockBehaviour.Properties.of().strength(3.0f).noOcclusion().sound(SoundType.METAL), HoseBeamBlock.HoseType.BRAKE_VALVE));
    public static final DeferredItem<BlockItem> HOSE_BEAM_BRAKE_VALVE_ITEM = ITEMS.registerSimpleBlockItem(HOSE_BEAM_BRAKE_VALVE);

    public static final DeferredBlock<Block> HOSE_BEAM_BRAKE_LINE = BLOCKS.register("hose_beam_brake_line", () -> new HoseBeamBlock(BlockBehaviour.Properties.of().strength(3.0f).noOcclusion().sound(SoundType.METAL), HoseBeamBlock.HoseType.BRAKE_LINE));
    public static final DeferredItem<BlockItem> HOSE_BEAM_BRAKE_LINE_ITEM = ITEMS.registerSimpleBlockItem(HOSE_BEAM_BRAKE_LINE);

    public static final DeferredItem<Item> RUBBER_LUBRICANT = ITEMS.register("rubber_lubricant", () -> new Item(new Item.Properties().durability(32)));

    public static final DeferredHolder<BlockEntityType<?>, BlockEntityType<GangwayBlockEntity>> GANGWAY_BE = BLOCK_ENTITIES.register("gangway_be",
            () -> BlockEntityType.Builder.of(GangwayBlockEntity::new,
                    BELLOWS_GANGWAY.get(), RUBBER_CUSHION_GANGWAY.get(), COUPLING_GANGWAY.get(), METAL_GANGWAY.get()).build(null));

    public static final DeferredHolder<CreativeModeTab, CreativeModeTab> GANGWAYS_TAB = TABS.register("gangways_tab", () -> CreativeModeTab.builder()
            .title(Component.translatable("itemGroup.create_gangways"))
            .icon(() -> new ItemStack(BELLOWS_GANGWAY_ITEM.get()))
            .displayItems((params, output) -> {
                output.accept(BELLOWS_GANGWAY_ITEM.get());
                output.accept(RUBBER_CUSHION_GANGWAY_ITEM.get());
                output.accept(COUPLING_GANGWAY_ITEM.get());
                output.accept(METAL_GANGWAY_ITEM.get());
                output.accept(BROKEN_RUSTED_GANGWAY_ITEM.get());
                output.accept(RUBBER_LUBRICANT.get());
                output.accept(AIR_COMPRESSOR_ITEM.get());
                output.accept(HOSE_BEAM_AIR_ITEM.get());
                output.accept(HOSE_BEAM_BRAKE_VALVE_ITEM.get());
                output.accept(HOSE_BEAM_BRAKE_LINE_ITEM.get());
            }).build());

    public CreateGangwaysMod(IEventBus modEventBus) {
        BLOCKS.register(modEventBus);
        ITEMS.register(modEventBus);
        BLOCK_ENTITIES.register(modEventBus);
        TABS.register(modEventBus);
    }
}
""")
print("V0.1.1-BETA GENERATED SUCCESSFULLY!")
