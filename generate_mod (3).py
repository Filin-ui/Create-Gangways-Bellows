import os, json
from PIL import Image, ImageDraw

ID = "create_gangways"
PKG = f"src/main/java/com/filin/{ID}"

for d in [
    f"{PKG}/block",
    "src/main/resources/META-INF",
    f"src/main/resources/assets/{ID}/blockstates",
    f"src/main/resources/assets/{ID}/models/block",
    f"src/main/resources/assets/{ID}/models/item",
    f"src/main/resources/assets/{ID}/textures/block",
    f"src/main/resources/assets/{ID}/textures/item",
    f"src/main/resources/assets/{ID}/lang",
]:
    os.makedirs(d, exist_ok=True)

def wf(p, c):
    with open(p, "w", encoding="utf-8") as f:
        f.write(c.lstrip("\n"))

wf("settings.gradle", """
pluginManagement { repositories { gradlePluginPortal(); maven { url = 'https://maven.neoforged.net/releases' } } }
plugins { id 'org.gradle.toolchains.foojay-resolver-convention' version '0.8.0' }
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
plugins { id 'java-library'; id 'net.neoforged.moddev' version '2.0.42-beta' }
version = mod_version
group = mod_group_id
base { archivesName = mod_id }
java.toolchain.languageVersion = JavaLanguageVersion.of(21)
neoForge { version = project.neo_version; mods { "${mod_id}" { sourceSet(sourceSets.main) } } }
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

tex(f"src/main/resources/assets/{ID}/textures/item/rubber_lubricant.png", 16, lambda d: (
    d.rectangle((6, 1, 9, 3), fill=(180, 185, 190, 255)),
    d.rectangle((5, 3, 10, 5), fill=(210, 165, 75, 255)),
    d.rectangle((4, 5, 11, 14), fill=(26, 28, 32, 255)),
    d.rectangle((5, 7, 10, 11), fill=(225, 225, 230, 255))
))

def bx(x1, y1, z1, x2, y2, z2):
    f = {"texture": "#all"}
    return {"from": [x1, y1, z1], "to": [x2, y2, z2], "faces": {"north": f, "south": f, "east": f, "west": f, "up": f, "down": f}}

M = {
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

for k, (c, el) in M.items():
    tex(f"src/main/resources/assets/{ID}/textures/block/{k}.png", 16, lambda d, col=c: d.rectangle((0, 0, 15, 15), fill=col, outline=(25, 27, 30, 255)))
    wf(f"src/main/resources/assets/{ID}/blockstates/{k}.json", json.dumps({"variants": {"": {"model": f"{ID}:block/{k}"}}}))
    wf(f"src/main/resources/assets/{ID}/models/block/{k}.json", json.dumps({"parent": "minecraft:block/block", "textures": {"all": f"{ID}:block/{k}", "particle": f"{ID}:block/{k}"}, "elements": el}))
    wf(f"src/main/resources/assets/{ID}/models/item/{k}.json", json.dumps({"parent": f"{ID}:block/{k}"}))

wf(f"src/main/resources/assets/{ID}/models/item/rubber_lubricant.json", json.dumps({"parent": "minecraft:item/generated", "textures": {"layer0": f"{ID}:item/rubber_lubricant"}}))

L = {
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
wf(f"src/main/resources/assets/{ID}/lang/en_us.json", json.dumps(L, ensure_ascii=False))
wf(f"src/main/resources/assets/{ID}/lang/ru_ru.json", json.dumps(L, ensure_ascii=False))

wf(f"{PKG}/block/GangwayBlock.java", """
package com.filin.create_gangways.block;

import com.filin.create_gangways.CreateGangwaysMod;
import net.minecraft.core.BlockPos;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.*;
import net.minecraft.util.RandomSource;
import net.minecraft.world.*;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.*;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.*;
import net.minecraft.world.level.block.state.properties.*;
import net.minecraft.world.phys.BlockHitResult;
import java.util.List;

public class GangwayBlock extends Block {
    public enum Type { BELLOWS, CUSHION, COUPLING, METAL }
    public static final IntegerProperty STAGE = IntegerProperty.create("stage", 0, 4);
    public static final BooleanProperty COUPLE = BooleanProperty.create("couple");
    private final Type type;

    public GangwayBlock(Properties p, Type t) {
        super(p);
        this.type = t;
        registerDefaultState(stateDefinition.any().setValue(STAGE, t == Type.CUSHION ? 4 : 0).setValue(COUPLE, true));
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> b) {
        b.add(STAGE, COUPLE);
    }

    @Override
    public boolean isRandomlyTicking(BlockState s) {
        return true;
    }

    @Override
    protected void randomTick(BlockState s, ServerLevel l, BlockPos p, RandomSource r) {
        int v = s.getValue(STAGE);
        if (type == Type.CUSHION && v > 0) l.setBlock(p, s.setValue(STAGE, v - 1), 3);
        else if (type != Type.CUSHION && v < 4) l.setBlock(p, s.setValue(STAGE, v + 1), 3);
    }

    @Override
    protected ItemInteractionResult useItemOn(ItemStack st, BlockState s, Level l, BlockPos p, Player pl, InteractionHand h, BlockHitResult hit) {
        if (st.is(CreateGangwaysMod.RUBBER_LUBRICANT.get()) && type != Type.METAL) {
            if (!l.isClientSide) {
                l.setBlock(p, s.setValue(STAGE, 0), 3);
                l.playSound(null, p, SoundEvents.HONEY_BLOCK_SLIDE, SoundSource.BLOCKS, 1f, 1.2f);
                if (!pl.isCreative()) st.hurtAndBreak(1, pl, LivingEntity.getSlotForHand(h));
                pl.displayClientMessage(Component.literal("§aСмазано! Твёрдость: 0%"), true);
            }
            return ItemInteractionResult.sidedSuccess(l.isClientSide);
        }
        if (type == Type.CUSHION && pl.getOffhandItem().getDescriptionId().contains("backtank")) {
            if (!l.isClientSide) {
                l.setBlock(p, s.setValue(STAGE, 4), 3);
                l.playSound(null, p, SoundEvents.BUBBLE_COLUMN_UPWARDS_AMBIENT, SoundSource.BLOCKS, 1f, 1.5f);
                pl.displayClientMessage(Component.literal("§bСуфле накачано: 100%"), true);
            }
            return ItemInteractionResult.sidedSuccess(l.isClientSide);
        }
        return super.useItemOn(st, s, l, p, pl, h, hit);
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState s, Level l, BlockPos p, Player pl, BlockHitResult hit) {
        if (!l.isClientSide) {
            int pct = s.getValue(STAGE) * 25;
            if (type == Type.METAL && pl.isShiftKeyDown()) {
                boolean n = !s.getValue(COUPLE);
                l.setBlock(p, s.setValue(COUPLE, n), 3);
                pl.displayClientMessage(Component.literal(n ? "§6[Сцепка + Переход]" : "§e[Только переход]"), true);
                return InteractionResult.SUCCESS;
            }
            pl.displayClientMessage(Component.literal(type == Type.METAL ? "§7Ржавость: §6" + pct + "%" : type == Type.CUSHION ? "§bВоздух: " + pct + "%" : "§7Твёрдость: §e" + pct + "%"), true);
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

wf(f"{PKG}/CreateGangwaysMod.java", """
package com.filin.create_gangways;

import com.filin.create_gangways.block.GangwayBlock;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.*;
import net.minecraft.world.level.block.*;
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

    public static final DeferredBlock<Block> BELLOWS = BLOCKS.register("bellows_gangway", () -> new GangwayBlock(BlockBehaviour.Properties.of().strength(2f).noOcclusion(), GangwayBlock.Type.BELLOWS));
    public static final DeferredItem<BlockItem> BELLOWS_I = ITEMS.registerSimpleBlockItem(BELLOWS);

    public static final DeferredBlock<Block> CUSHION = BLOCKS.register("rubber_cushion_gangway", () -> new GangwayBlock(BlockBehaviour.Properties.of().strength(2.5f).noOcclusion(), GangwayBlock.Type.CUSHION));
    public static final DeferredItem<BlockItem> CUSHION_I = ITEMS.registerSimpleBlockItem(CUSHION);

    public static final DeferredBlock<Block> COUPLING = BLOCKS.register("coupling_gangway", () -> new GangwayBlock(BlockBehaviour.Properties.of().strength(3.5f).noOcclusion(), GangwayBlock.Type.COUPLING));
    public static final DeferredItem<BlockItem> COUPLING_I = ITEMS.registerSimpleBlockItem(COUPLING);

    public static final DeferredBlock<Block> METAL = BLOCKS.register("metal_gangway", () -> new GangwayBlock(BlockBehaviour.Properties.of().strength(5f).noOcclusion(), GangwayBlock.Type.METAL));
    public static final DeferredItem<BlockItem> METAL_I = ITEMS.registerSimpleBlockItem(METAL);

    public static final DeferredBlock<Block> BROKEN = BLOCKS.register("broken_rusted_gangway", () -> new Block(BlockBehaviour.Properties.of().strength(2f).noOcclusion()));
    public static final DeferredItem<BlockItem> BROKEN_I = ITEMS.registerSimpleBlockItem(BROKEN);

    public static final DeferredBlock<Block> COMP = BLOCKS.register("air_compressor", () -> new Block(BlockBehaviour.Properties.of().strength(4f).noOcclusion()));
    public static final DeferredItem<BlockItem> COMP_I = ITEMS.registerSimpleBlockItem(COMP);

    public static final DeferredBlock<Block> H_AIR = BLOCKS.register("hose_beam_air", () -> new Block(BlockBehaviour.Properties.of().strength(3f).noOcclusion()));
    public static final DeferredItem<BlockItem> H_AIR_I = ITEMS.registerSimpleBlockItem(H_AIR);

    public static final DeferredBlock<Block> H_VALVE = BLOCKS.register("hose_beam_brake_valve", () -> new Block(BlockBehaviour.Properties.of().strength(3f).noOcclusion()));
    public static final DeferredItem<BlockItem> H_VALVE_I = ITEMS.registerSimpleBlockItem(H_VALVE);

    public static final DeferredBlock<Block> H_LINE = BLOCKS.register("hose_beam_brake_line", () -> new Block(BlockBehaviour.Properties.of().strength(3f).noOcclusion()));
    public static final DeferredItem<BlockItem> H_LINE_I = ITEMS.registerSimpleBlockItem(H_LINE);

    public static final DeferredItem<Item> RUBBER_LUBRICANT = ITEMS.register("rubber_lubricant", () -> new Item(new Item.Properties().durability(32)));

    public static final DeferredHolder<CreativeModeTab, CreativeModeTab> TAB = TABS.register("tab", () -> CreativeModeTab.builder()
            .title(Component.translatable("itemGroup.create_gangways"))
            .icon(() -> new ItemStack(BELLOWS_I.get()))
            .displayItems((p, o) -> {
                o.accept(BELLOWS_I.get());
                o.accept(CUSHION_I.get());
                o.accept(COUPLING_I.get());
                o.accept(METAL_I.get());
                o.accept(BROKEN_I.get());
                o.accept(RUBBER_LUBRICANT.get());
                o.accept(COMP_I.get());
                o.accept(H_AIR_I.get());
                o.accept(H_VALVE_I.get());
                o.accept(H_LINE_I.get());
            }).build());

    public CreateGangwaysMod(IEventBus b) {
        BLOCKS.register(b);
        ITEMS.register(b);
        TABS.register(b);
    }
}
""")

print("ALL GENERATED CLEANLY!")
