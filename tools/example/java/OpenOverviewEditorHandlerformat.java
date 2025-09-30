package eu.cloudscaleproject.env.overview.handlers;

import eu.cloudscaleproject.env.common.CommandExecutor;
import eu.cloudscaleproject.env.overview.editors.OverviewTabItemExtension;
import org.eclipse.e4.core.di.annotations.Execute;

public class OpenOverviewEditorHandler {

  @Execute
  public void execute(CommandExecutor ex) {

    ex.execute(
        "eu.cloudscaleproject.env.toolchain.command.openprojecteditor",
        OverviewTabItemExtension.ID);
  }
}
