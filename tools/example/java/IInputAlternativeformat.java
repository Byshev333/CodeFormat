package eu.cloudscaleproject.env.toolchain.resources.types;

import eu.cloudscaleproject.env.toolchain.CSTool;
import java.util.List;

public interface IInputAlternative extends IEditorInputResource {

  public CSTool getTool();

  public List<IConfigAlternative> getConfigAlternatives();

  public List<IResultAlternative> getResultAlternatives();
}
