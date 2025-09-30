package org.scaledl.overview.diagram.editor.system;

import org.scaledl.overview.architecture.CloudEnvironment;
import org.scaledl.overview.diagram.util.ModelObject;

public class CloudProviderModel extends ModelObject {

  private CloudEnvironment cloudEnvironment;

  public CloudEnvironment getCloudProvider() {
    return cloudEnvironment;
  }

  public void setCloudProvider(CloudEnvironment cloudProvider) {
    this.firePropertyChange(
        "cloudProvider", this.cloudEnvironment, this.cloudEnvironment = cloudProvider);
  }
}
