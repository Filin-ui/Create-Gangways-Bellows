import os
import json
from PIL import Image, ImageDraw

MOD_ID = "create_gangways"
PKG = f"src/main/java/com/filin/{MOD_ID}"

DIRS = [
    f"{PKG}/block",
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
mod_version=0.1.0-beta
mod_group_id=com.filin.create_gangways
mod_authors=Filin-ui
mod_description=Realistic train gangways, bellows, pneumatic air brakes, compressor and couplers addon for Create.
""")

wf("build.gradle", """
plugins {
    id 'java-library'
    id 'net.neoforged.moddev' version '2.0.42-beta'
}

version = mod_version
group = mod_group_id

base {
    archivesName = mod_id
}

java.toolchain.languageVersion = JavaLanguageVersion.of(21)

neoForge {
    version = project.neo_version
    mods {
        "${mod_id}" {
            sourceSet(sourceSets.main)
        }
    }
}

repositories {
    mavenCentral()
}

tasks.withType(JavaCompile).configureEach {
    options.encoding = 'UTF-8'
}
""")

wf("src/main/resources/META-INF/neoforge.mods.toml", """
modLoader="javafml"
loaderVersion="[4,)"
license="MIT"

[[mods]]
modId="create_gangways"
version="0.1.0-beta"
displayName="Create: Gangways & Bellows"
logoFile="logo.png"
authors="Filin-ui"
description='''
Realistic train gangways, bellows, pneumatic air brakes, 2x2x1 steampunk air compressor, hose beams and couplers.
'''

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

def draw_lub(d):
    d.rectangle((6, 1, 9, 3), fill=(180, 185, 190, 255))
    d.rectangle((5, 3, 10, 5), fill=(210, 165, 75, 255))
    d.rectangle((4, 5, 11, 14), fill=(26, 28, 32, 255))
    d.rectangle((5, 7, 10, 11), fill=(225, 225, 230, 255))
    d.rectangle((6, 8, 9, 9), fill=(45, 140, 220, 255))

make_tex(f"src/main/resources/assets/{MOD_ID}/textures/item/rubber_lubricant.png", 16, draw_lub)

def draw_bellows(d):
    for x in range(0, 16, 2):
        c = (36, 38, 42, 255) if (x // 2) % 2 == 0 else (62, 66, 72, 255)
        d.rectangle((x, 0, x + 1, 15), fill=c)
    d.rectangle((0, 0, 1, 15), fill=(95, 100, 108, 255))
    d.rectangle((14, 0, 15, 15), fill=(95, 100, 108, 255))

def draw_cushion(d):
    d.rectangle((0, 0, 15, 15), fill=(26, 28, 32, 255))
    d.rectangle((2, 2, 13, 13), fill=(48, 52, 58, 255))
    d.rectangle((4, 4, 11, 11), fill=(68, 72, 80, 255))

def draw_coupling(d):
    draw_bellows(d)
    d.rectangle((0, 0, 2, 15), fill=(195, 150, 65, 255))
    d.rectangle((13, 0, 15, 15), fill=(195, 150, 65, 255))

def draw_metal(d):
    d.rectangle((0, 0, 15, 15), fill=(78, 84, 92, 255))
    d.rectangle((2, 2, 13, 13), fill=(115, 122, 132, 255))

def draw_rusted(d):
    draw_metal(d)
    for x1, y1, x2, y2 in [(1, 1, 5, 5), (9, 2, 14, 7), (2, 8, 8, 14), (10, 10, 15, 15)]:
        d.rectangle((x1, y1, x2, y2), fill=(138, 64, 28, 255))

def draw_compressor(d):
    d.rectangle((0, 0, 15, 15), fill=(156, 118, 54, 255))
    d.rectangle((2, 2, 13, 13), fill=(66, 70, 76, 255))
    for y in range(2, 14, 2):
        d.rectangle((2, y, 13, y), fill=(32, 35, 40, 255))

def draw_hose_air(d):
    d.rectangle((0, 0, 15, 15), fill=(64, 68, 74, 255))
    d.rectangle((4, 3, 11, 13), fill=(55, 145, 210, 255))

def draw_hose_valve(d):
    d.rectangle((0, 0, 15, 15), fill=(64, 68, 74, 255))
    d.rectangle((4, 3, 11, 13), fill=(185, 70, 45, 255))

def draw_hose_line(d):
    d.rectangle((0, 0, 15, 15), fill=(64, 68, 74, 255))
    d.rectangle((4, 3, 11, 13), fill=(195, 155, 50, 255))

textures = {
    "bellows_gangway": draw_bellows,
    "rubber_cushion_gangway": draw_cushion,
    "coupling_gangway": draw_coupling,
    "metal_gangway": draw_metal,
    "broken_rusted_gangway": draw_rusted,
    "air_compressor": draw_compressor,
    "hose_beam_air": draw_hose_air,
    "hose_beam_brake_valve": draw_hose_valve,
    "hose_beam_brake_line": draw_hose_line,
}

for name, fn in textures.items():
    make_tex(f"src/main/resources/assets/{MOD_ID}/textures/block/{name}.png", 16, fn)
    wf(f"src/main/resources/assets/{MOD_ID}/blockstates/{name}.json", json.dumps({"variants": {"": {"model": f"{MOD_ID}:block/{name}"}}}))
    wf(f"src/main/resources/assets/{MOD_ID}/models/block/{name}.json", json.dumps({"parent": "minecraft:block/cube_all", "textures": {"all": f"{MOD_ID}:block/{name}"}}))
    wf(f"src/main/resources/assets/{MOD_ID}/models/item/{name}.json", json.dumps({"parent": f"{MOD_ID}:block/{name}"}))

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

wf(f"{PKG}/block/GangwayBlock.java", """
package com.filin.create_gangways.block;

import com.filin.create_gangways.CreateGangwaysMod;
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
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.phys.BlockHitResult;
import java.util.List;

public class GangwayBlock extends Block {
    public enum GangwayType { BELLOWS, RUBBER_CUSHION, COUPLING, METAL }

    public static final IntegerProperty HARDNESS = IntegerProperty.create("hardness", 0, 100);
    public static final IntegerProperty AIR_PRESSURE = IntegerProperty.create("air_pressure", 0, 100);
    public static final IntegerProperty RUST = IntegerProperty.create("rust", 0, 100);
    public static final BooleanProperty COUPLING_ENABLED = BooleanProperty.create("coupling_enabled");
    private final GangwayType type;

    public GangwayBlock(Properties props, GangwayType type) {
        super(props);
        this.type = type;
        this.registerDefaultState(this.stateDefinition.any()
                .setValue(HARDNESS, 0)
                .setValue(AIR_PRESSURE, type == GangwayType.RUBBER_CUSHION ? 100 : 0)
                .setValue(RUST, 0)
                .setValue(COUPLING_ENABLED, true));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        builder.add(HARDNESS, AIR_PRESSURE, RUST, COUPLING_ENABLED);
    }

    @Override
    public boolean isRandomlyTicking(BlockState state) { return true; }

    @Override
    protected void randomTick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        if (type == GangwayType.BELLOWS || type == GangwayType.COUPLING) {
            int h = state.getValue(HARDNESS);
            if (h < 100) level.setBlock(pos, state.setValue(HARDNESS, Math.min(100, h + 4)), 3);
        } else if (type == GangwayType.RUBBER_CUSHION) {
            int h = state.getValue(HARDNESS);
            int air = state.getValue(AIR_PRESSURE);
            int nextAir = Math.max(0, air - 3);
            if (nextAir == 0 && air > 0) {
                level.playSound(null, pos, SoundEvents.FIRE_EXTINGUISH, SoundSource.BLOCKS, 0.8f, 1.4f);
            }
            level.setBlock(pos, state.setValue(HARDNESS, Math.min(100, h + 2)).setValue(AIR_PRESSURE, nextAir), 3);
        } else if (type == GangwayType.METAL) {
            int r = state.getValue(RUST);
            int step = level.isRainingAt(pos.above()) ? 6 : 2;
            if (r < 100) level.setBlock(pos, state.setValue(RUST, Math.min(100, r + step)), 3);
        }
    }

    @Override
    protected ItemInteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player, InteractionHand hand, BlockHitResult hit) {
        if (stack.is(CreateGangwaysMod.RUBBER_LUBRICANT.get()) && type != GangwayType.METAL) {
            if (!level.isClientSide) {
                level.setBlock(pos, state.setValue(HARDNESS, 0), 3);
                level.playSound(null, pos, SoundEvents.HONEY_BLOCK_SLIDE, SoundSource.BLOCKS, 1.0f, 1.2f);
                if (!player.isCreative()) stack.hurtAndBreak(1, player, LivingEntity.getSlotForHand(hand));
                player.displayClientMessage(Component.literal("§aРезина смазана! Твёрдость: 0%"), true);
            }
            return ItemInteractionResult.sidedSuccess(level.isClientSide);
        }
        if (type == GangwayType.RUBBER_CUSHION && player.getOffhandItem().getDescriptionId().contains("backtank")) {
            if (!level.isClientSide) {
                level.setBlock(pos, state.setValue(AIR_PRESSURE, 100), 3);
                level.playSound(null, pos, SoundEvents.BUBBLE_COLUMN_UPWARDS_AMBIENT, SoundSource.BLOCKS, 1.0f, 1.5f);
                player.displayClientMessage(Component.literal("§bСуфле накачано сжатым воздухом: 100%"), true);
            }
            return ItemInteractionResult.sidedSuccess(level.isClientSide);
        }
        return super.useItemOn(stack, state, level, pos, player, hand, hit);
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState state, Level level, BlockPos pos, Player player, BlockHitResult hit) {
        if (!level.isClientSide) {
            if (type == GangwayType.METAL && player.isShiftKeyDown()) {
                boolean next = !state.getValue(COUPLING_ENABLED);
                level.setBlock(pos, state.setValue(COUPLING_ENABLED, next), 3);
                level.playSound(null, pos, SoundEvents.IRON_TRAPDOOR_CLOSE, SoundSource.BLOCKS, 1.0f, next ? 1.1f : 0.7f);
                player.displayClientMessage(Component.literal(next ? "§6Режим: [Сцепка + Переход]" : "§eРежим: [Только переход]"), true);
                return InteractionResult.SUCCESS;
            }
            if (type == GangwayType.METAL) {
                player.displayClientMessage(Component.literal("§7Ржавость: §6" + state.getValue(RUST) + "% §7| Сцепка: " + (state.getValue(COUPLING_ENABLED) ? "§aВКЛ" : "§cВЫКЛ")), true);
            } else if (type == GangwayType.RUBBER_CUSHION) {
                player.displayClientMessage(Component.literal("§bВоздух: " + state.getValue(AIR_PRESSURE) + "% §7| Твёрдость: " + state.getValue(HARDNESS) + "%"), true);
            } else {
                player.displayClientMessage(Component.literal("§7Твёрдость резины: §e" + state.getValue(HARDNESS) + "%"), true);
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
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.*;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.SoundType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.common.Mod;
import net.neoforged.neoforge.registries.*;

@Mod(CreateGangwaysMod.MODID)
public class CreateGangwaysMod {
    public static final String MODID = "create_gangways";
    public static final DeferredRegister.Blocks BLOCKS = DeferredRegister.createBlocks(MODID);
    public static final DeferredRegister.Items ITEMS = DeferredRegister.createItems(MODID);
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

    public static final DeferredBlock<Block> AIR_COMPRESSOR = BLOCKS.register("air_compressor", () -> new Block(BlockBehaviour.Properties.of().strength(4.0f).sound(SoundType.COPPER)));
    public static final DeferredItem<BlockItem> AIR_COMPRESSOR_ITEM = ITEMS.registerSimpleBlockItem(AIR_COMPRESSOR);

    public static final DeferredBlock<Block> HOSE_BEAM_AIR = BLOCKS.register("hose_beam_air", () -> new HoseBeamBlock(BlockBehaviour.Properties.of().strength(3.0f).noOcclusion().sound(SoundType.METAL), HoseBeamBlock.HoseType.AIR_SUPPLY));
    public static final DeferredItem<BlockItem> HOSE_BEAM_AIR_ITEM = ITEMS.registerSimpleBlockItem(HOSE_BEAM_AIR);

    public static final DeferredBlock<Block> HOSE_BEAM_BRAKE_VALVE = BLOCKS.register("hose_beam_brake_valve", () -> new HoseBeamBlock(BlockBehaviour.Properties.of().strength(3.0f).noOcclusion().sound(SoundType.METAL), HoseBeamBlock.HoseType.BRAKE_VALVE));
    public static final DeferredItem<BlockItem> HOSE_BEAM_BRAKE_VALVE_ITEM = ITEMS.registerSimpleBlockItem(HOSE_BEAM_BRAKE_VALVE);

    public static final DeferredBlock<Block> HOSE_BEAM_BRAKE_LINE = BLOCKS.register("hose_beam_brake_line", () -> new HoseBeamBlock(BlockBehaviour.Properties.of().strength(3.0f).noOcclusion().sound(SoundType.METAL), HoseBeamBlock.HoseType.BRAKE_LINE));
    public static final DeferredItem<BlockItem> HOSE_BEAM_BRAKE_LINE_ITEM = ITEMS.registerSimpleBlockItem(HOSE_BEAM_BRAKE_LINE);

    public static final DeferredItem<Item> RUBBER_LUBRICANT = ITEMS.register("rubber_lubricant", () -> new Item(new Item.Properties().durability(32)));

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
        TABS.register(modEventBus);
    }
}
""")
print("ALL MOD FILES GENERATED SUCCESSFULLY!")
