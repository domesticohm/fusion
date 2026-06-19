import adsk.core
import adsk.fusion
import traceback

app = None
ui = None

CMD_ID = 'boxMakerCommand'
CMD_NAME = 'Box Maker'
CMD_DESCRIPTION = 'Creates a box with the specified width, depth, and height'
PANEL_ID = 'SolidCreatePanel'

# Fusion drops event handlers if they're garbage collected, so keep references alive.
local_handlers = []


def run(context):
    global app, ui
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface

        existing_cmd_def = ui.commandDefinitions.itemById(CMD_ID)
        if existing_cmd_def:
            existing_cmd_def.deleteMe()

        cmd_def = ui.commandDefinitions.addButtonDefinition(
            CMD_ID, CMD_NAME, CMD_DESCRIPTION, ''
        )

        on_command_created = CommandCreatedHandler()
        cmd_def.commandCreated.add(on_command_created)
        local_handlers.append(on_command_created)

        create_panel = ui.allToolbarPanels.itemById(PANEL_ID)
        control = create_panel.controls.addCommand(cmd_def)
        control.isPromoted = True
    except:
        if ui:
            ui.messageBox('BoxMaker failed to start:\n{}'.format(traceback.format_exc()))


def stop(context):
    try:
        create_panel = ui.allToolbarPanels.itemById(PANEL_ID)
        control = create_panel.controls.itemById(CMD_ID)
        if control:
            control.deleteMe()

        cmd_def = ui.commandDefinitions.itemById(CMD_ID)
        if cmd_def:
            cmd_def.deleteMe()
    except:
        if ui:
            ui.messageBox('BoxMaker failed to stop:\n{}'.format(traceback.format_exc()))


class CommandCreatedHandler(adsk.core.CommandCreatedEventHandler):
    def notify(self, args):
        try:
            cmd = args.command
            inputs = cmd.commandInputs

            default_units = app.activeProduct.unitsManager.defaultLengthUnits

            inputs.addValueInput(
                'width', 'Width', default_units,
                adsk.core.ValueInput.createByReal(5.0)
            )
            inputs.addValueInput(
                'depth', 'Depth', default_units,
                adsk.core.ValueInput.createByReal(5.0)
            )
            inputs.addValueInput(
                'height', 'Height', default_units,
                adsk.core.ValueInput.createByReal(5.0)
            )

            on_execute = CommandExecuteHandler()
            cmd.execute.add(on_execute)
            local_handlers.append(on_execute)

            on_destroy = CommandDestroyHandler()
            cmd.destroy.add(on_destroy)
            local_handlers.append(on_destroy)
        except:
            if ui:
                ui.messageBox('Failed:\n{}'.format(traceback.format_exc()))


class CommandExecuteHandler(adsk.core.CommandEventHandler):
    def notify(self, args):
        try:
            inputs = args.command.commandInputs
            width = inputs.itemById('width').value
            depth = inputs.itemById('depth').value
            height = inputs.itemById('height').value

            design = adsk.fusion.Design.cast(app.activeProduct)
            root_comp = design.rootComponent

            sketch = root_comp.sketches.add(root_comp.xYConstructionPlane)
            lines = sketch.sketchCurves.sketchLines
            lines.addTwoPointRectangle(
                adsk.core.Point3D.create(0, 0, 0),
                adsk.core.Point3D.create(width, depth, 0)
            )

            profile = sketch.profiles.item(0)

            extrudes = root_comp.features.extrudeFeatures
            ext_input = extrudes.createInput(
                profile, adsk.fusion.FeatureOperations.NewBodyFeatureOperation
            )
            ext_input.setDistanceExtent(False, adsk.core.ValueInput.createByReal(height))
            extrudes.add(ext_input)
        except:
            if ui:
                ui.messageBox('Failed:\n{}'.format(traceback.format_exc()))


class CommandDestroyHandler(adsk.core.CommandEventHandler):
    def notify(self, args):
        local_handlers.clear()
