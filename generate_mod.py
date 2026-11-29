import os, json
from PIL import Image, ImageDraw

MOD_ID = "create_gangways"
PKG = f"src/main/java/com/filin/{MOD_ID}"

for d in [
    f"{PKG}/block",
    "src/main/resources/META-INF",
    f"src/main/resources/assets/{MOD_ID}/blockstates",
    f"src/main/resources/assets/{MOD_ID}/models/block",
    f"src/main/resources/assets/{MOD_ID}/models/item",
    f"src/main/resources/assets/{MOD_ID}/textures/block",
    f"src/main/resources/assets/{MOD_ID}/textures/item",
    f"src/main/resources/assets/{MOD_ID}/lang",
]:
    os.makedirs(d, exist_ok=True)

def wf(p, c):
    with open(p, "w", encoding="utf-8") as f:
        f.write(c.lstrip("\n"))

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
    mods { "${mod_id}" { sourceSet(sourceSets.main) } }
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
description="Realistic train gangways, bellows, pneumatic air brakes and compressor."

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

def tex(path, size, fn):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    fn(ImageDraw.Draw(img))
    img.save(path)

tex("src/main/resources/logo.png", 64, lambda d: (
    d.ellipse((4, 4, 59, 59), fill=(28, 72, 128, 255), outline=(140, 195, 255, 255), width=3),
    d.rectangle((16, 18, 47, 45), fill=(55, 60, 68, 255)),
    d.rectangle((12, 16, 16, 47), fill=(185, 145, 70, 255)),
    d.rectangle((47, 16, 51, 47), fill=(185, 145, 70, 255))
))

tex(f"src/main/resources/assets/{MOD_ID}/textures/item/rubber_lubricant.png", 16, lambda d: (
    d.rectangle((6, 1, 9, 3), fill=(180, 185, 190, 255)),
    d.rectangle((5, 3, 10, 5), fill=(210, 165, 75, 255)),
    d.rectangle((4, 5, 11, 14), fill=(26, 28, 32, 255)),
    d.rectangle((5, 7, 10, 11), fill=(225, 225, 230, 255))
))

def bx(x1, y1, z1, x2, y2, z2):
    f = {"texture": "#all"}
    return {"from": [x1, y1, z1], "to": [x2, y2, z2], "faces": {"north": f, "south": f, "east": f, "west": f, "up": f, "down": f}}

models_3d = {
    "bellows_gangway": ((48, 52, 58, 255), [bx(1, 0, 0, 3, 16, 16), bx(13, 0, 0, 15, 16, 16), bx(1, 14, 0, 15, 16, 16), bx(1, 0, 0, 15, 2, 16)]),
    "rubber_cushion_gangway": ((28, 30, 34, 255), [bx(1, 0, 2, 4, 16, 14), bx(12, 0, 2, 15, 16, 14), bx(1, 13, 2, 15, 16, 14)]),
    "coupling_gangway": ((75, 82, 92, 255), [bx(0, 0, 0, 3, 16, 16), bx(13, 0, 0, 16, 16, 16), bx(0, 13, 0, 16, 16, 16), bx(0, 0, 0, 16, 2, 16)]),
    "metal_gangway": ((105, 112, 122, 255), [bx(1, 0, 3, 3, 16, 13), bx(13, 0, 3, 15, 16, 13), bx(1, 14, 3, 15, 16, 13), bx(1, 0, 1, 15, 2, 15)]),
    "broken_rusted_gangway": ((138, 64, 28, 255), [bx(1, 0, 5, 3, 13, 11), bx(13, 0, 5, 15, 9, 11), bx(2, 0, 2, 14, 2, 14)]),
    "air_compressor": ((165, 125, 58, 255), [bx(0, 0, 0, 16, 14, 16), bx(2, 14, 2, 14, 16, 14)]),
    "hose_beam_air": ((55, 130, 190, 255), [bx(0, 11, 5, 16, 16, 11), bx(4, 3, 7, 6, 11, 9), bx(10, 4, 7, 12, 11, 9)]),
    "hose_beam_brake_valve": ((180, 65, 45, 255), [bx(0, 11, 5, 16, 16, 11), bx(6, 2, 6, 10, 11, 10)]),
    "hose_beam_brake_line": ((195, 155, 50, 255), [bx(0, 11, 5, 16, 16, 11), bx(3, 2, 7, 5, 11, 9), bx(11, 2, 7, 13, 11, 9)]),
}

for name, (col, elems) in models_3d.items():
    tex(f"src/main/resources/assets/{MOD_ID}/textures/block/{name}.png", 16, lambda d, c=col: d.rectangle((0, 0, 15, 15), fill=c, outline=(25, 27, 30, 255)))
    wf(f"src/main/resources/assets/{MOD_ID}/blockstates/{name}.json", json.dumps({"variants": {"": {"model": f"{MOD_ID}:block/{name}"}}}))
    wf(f"src/main/resources/assets/{MOD_ID}/models/block/{name}.json", json.dumps({"parent": "minecraft:block/block", "textures": {"all": f"{MOD_ID}:block/{name}", "particle": f"{MOD_ID}:block/{name}"}, "elements": elems}))
    wf(f"src/main/resources/assets/{MOD_ID}/models/item/{name}.json", json.dumps({"parent": f"{MOD_ID}:block/{name}"}))

wf(f"src/main/resources/assets/{MOD_ID}/models/item/rubber_lubricant.json", json.dumps({"parent": "minecraft:item/generated", "textures": {"layer0": f"{MOD_ID}:item/rubber_lubricant"}}))

lang = {
    "itemGroup.create_gangways": "Create: Gangways & Bellows",
    "block.create_gangways.bellows_gangway": "Резиновая гармошка",
    "block.create_gangways.rubber_cushion_gangway": "Мягкий переход (Суфле)",
    "block.create_gangways.coupling_gangway": "Силовой переход-сцепка",
    "block.create_gangways.metal_gangway": "Крепкий металлический переход",
    "block.create_gangways.broken_rusted_gangway": "Сломанный ржавый переход (Трофей)",
    "block.create_gangways.air_compressor": "Компрессор сжатого воздуха (2x2x1)",
    "block.create_gangways.hose_beam_air": "Балка со шлангом: Сжатый воздух",
    "block.create_gangways.hose_beam_brake_valve": "Балка со шлангом: Воздушные тормоза",
    "block.create_gangways.hose_beam_brake_line": "Балка со шлангом: Магистральный тормоз",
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
import net.minecraft.world.entity.EquipmentSlot;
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

    public static final IntegerProperty STAGE = IntegerProperty.create("stage", 0, 4);
    public static final BooleanProperty COUPLING_ENABLED = BooleanProperty.create("coupling_enabled");
    private final GangwayType type;

    public GangwayBlock(Properties props, GangwayType type) {
        super(props);
        this.type = type;
        this.registerDefaultState(this.stateDefinition.any()
                .setValue(STAGE, type == GangwayType.RUBBER_CUSHION ? 4 : 0)
                .setValue(COUPLING_ENABLED, true));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        builder.add(STAGE, COUPLING_ENABLED);
    }

    @Override
    public boolean isRandomlyTicking(BlockState state) {
        return true;
    }

    @Override
    protected void randomTick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        int s = state.getValue(STAGE);
        if (type == GangwayType.RUBBER_CUSHION) {
            if (s > 0) {
                level.setBlock(pos, state.setValue(STAGE, s - 1), 3);
                if (s - 1 == 0) {
                    level.playSound(null, pos, SoundEvents.FIRE_EXTINGUISH, SoundSource.BLOCKS, 0.8f, 1.4f);
                }
            }
        } else if (s < 4) {
            level.setBlock(pos, state.setValue(STAGE, s + 1), 3);
        }
    }

    @Override
    protected ItemInteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player, InteractionHand hand, BlockHitResult hit) {
        if (stack.is(CreateGangwaysMod.RUBBER_LUBRICANT.get()) && type != GangwayType.METAL) {
            if (!level.isClientSide) {
                level.setBlock(pos, state.setValue(STAGE, 0), 3);
                level.playSound(null, pos, SoundEvents.HONEY_BLOCK_SLIDE, SoundSource.BLOCKS, 1.0f, 1.2f);
                if (!player.isCreative()) {
                    EquipmentSlot slot = hand == InteractionHand.MAIN_HAND ? EquipmentSlot.MAINHAND : EquipmentSlot.OFFHAND;
                    stack.hurtAndBreak(1, player, slot);
                }
                player.displayClientMessage(Component.literal("§aРезина смазана! Твёрдость: 0%"), true);
            }
            return ItemInteractionResult.sidedSuccess(level.isClientSide);
        }
        if (type == GangwayType.RUBBER_CUSHION && player.getOffhandItem().getDescriptionId().contains("backtank")) {
            if (!level.isClientSide) {
                level.setBlock(pos, state.setValue(STAGE, 4), 3);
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
            int pct = state.getValue(STAGE) * 25;
            if (type == GangwayType.METAL && player.isShiftKeyDown()) {
                boolean next = !state.getValue(COUPLING_ENABLED);
                level.setBlock(pos, state.setValue(COUPLING_ENABLED, next), 3);
                level.playSound(null, pos, SoundEvents.IRON_TRAPDOOR_CLOSE, SoundSource.BLOCKS, 1.0f, next ? 1.1f : 0.7f);
                player.displayClientMessage(Component.literal(next ? "§6Режим: [Сцепка + Переход]" : "§eРежим: [Только переход]"), true);
                return InteractionResult.SUCCESS;
            }
            if (type == GangwayType.METAL) {
                player.displayClientMessage(Component.literal("§7Ржавость: §6" + pct + "% §7| Сцепка: " + (state.getValue(COUPLING_ENABLED) ? "§aВКЛ" : "§cВЫКЛ")), true);
            } else if (type == GangwayType.RUBBER_CUSHION) {
                player.displayClientMessage(Component.literal("§bДавление воздуха: " + pct + "%"), true);
            } else {
                player.displayClientMessage(Component.literal("§7Твёрдость резины: §e" + pct + "%"), true);
            }
        }
        return InteractionResult.SUCCESS;
    }

    @Override
    public void appendHoverText(ItemStack stack, Item.TooltipContext ctx, List<Component> tooltip, TooltipFlag flag) {
        switch (type) {
            case BELLOWS -> tooltip.add(Component.literal("§7Герметичная гармошка. Твердеет без движения, рвётся при >25% на поворотах."));
            case RUBBER_CUSHION -> tooltip.add(Component.literal("§7Негерметична, требует накачки сжатым воздухом (баллон в левой руке или шланг)."));
            case COUPLING -> tooltip.add(Component.literal("§7Усиленный переход 2-в-1: заменяет автосцепку, держит резкие повороты."));
            case METAL -> tooltip.add(Component.literal("§7Стальной переход. Shift+ПКМ: режим сцепки. Ржавеет и ломается при >70%."));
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
            if (powered != state.getValue(BRAKES_ACTIVE)) {
                level.setBlock(pos, state.setValue(BRAKES_ACTIVE, powered), 3);
                if (!powered && level instanceof ServerLevel sl) {
                    sl.sendParticles(ParticleTypes.CLOUD, pos.getX() + 0.5, pos.getY() + 0.2, pos.getZ() + 0.5, 18, 0.4, 0.2, 0.4, 0.05);
                    level.playSound(null, pos, SoundEvents.FIRE_EXTINGUISH, SoundSource.BLOCKS, 0.9f, 1.3f);
                }
            }
        }
    }

    @Override
    public void appendHoverText(ItemStack stack, Item.TooltipContext ctx, List<Component> tooltip, TooltipFlag flag) {
        switch (hoseType) {
            case AIR_SUPPLY -> tooltip.add(Component.literal("§bПодаёт сжатый воздух в мягкие переходы и баки поезда."));
            case BRAKE_VALVE -> tooltip.add(Component.literal("§cВоздушные тормоза локомотива: спускает пар при отпускании."));
            case BRAKE_LINE -> tooltip.add(Component.literal("§eМагистральный шланг: передаёт сигнал тормозов по составу."));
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
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.CreativeModeTab;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.SoundType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.common.Mod;
import net.neoforged.neoforge.registries.DeferredBlock;
import net.neoforged.neoforge.registries.DeferredHolder;
import net.neoforged.neoforge.registries.DeferredItem;
import net.neoforged.neoforge.registries.DeferredRegister;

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

    public static final DeferredBlock<Block> AIR_COMPRESSOR = BLOCKS.register("air_compressor", () -> new Block(BlockBehaviour.Properties.of().strength(4.0f).noOcclusion().sound(SoundType.COPPER)));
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
print("ALL GENERATED CLEANLY!")
