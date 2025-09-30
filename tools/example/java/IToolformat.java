package eu.cloudscaleproject.env.toolchain;

import eu.cloudscaleproject.env.toolchain.resources.IResourceProviderFactory;
import org.eclipse.swt.graphics.Image;

/**
 * @author Vito Čuček <vito.cucek@xlab.si>
 */
public interface ITool {

  public String getToolName();

  public String getToolID();

  public Image getToolImage();

  public IResourceProviderFactory getResourceProviderFactories();
}
